"""Laboratorio M01/M02 · Mini-planta Modbus TCP + mini-SCADA.

La planta es un servidor Modbus TCP mínimo escrito a mano (asyncio, sin librerías):
así se ve la trama real (cabecera MBAP + PDU). El SCADA usa la librería pymodbus
(cliente, versión fijada a 3.16.2 en requirements.txt).

Uso (dos terminales):
    python lab_modbus.py planta         # servidor: depósito que se llena y vacía
    python lab_modbus.py scada          # cliente: sondea, escala, calidad, banda muerta, alarma

Mapa Modbus de la planta (device_id = 1):
    HR 40001-40002 (offset 0-1): nivel del depósito, float32 CDAB, en %
    HR 40003       (offset 2)  : caudal de entrada en bruto, 0..27648 → 0..50 m³/h
    Coil 00001     (offset 0)  : bomba de vaciado (1 = en marcha). El SCADA puede escribirla.

Solo en local (127.0.0.1). Modbus no tiene autenticación: cualquiera que llegue al
puerto puede escribir. Esto se verá en M11 (ciberseguridad).
"""
from __future__ import annotations

import asyncio
import random
import sys

import struct

from pymodbus.client import AsyncModbusTcpClient

import tags

HOST, PUERTO, DEV = "127.0.0.1", 5020, 1


class MiniPLC:
    """Memoria Modbus de la planta: 16 holding registers y 8 coils (offsets base 0)."""

    def __init__(self) -> None:
        self.hr = [0] * 16
        self.co = [False] * 8

    def atender(self, pdu: bytes) -> bytes:
        """Procesa una PDU (código de función + datos) y devuelve la PDU de respuesta."""
        fc = pdu[0]
        try:
            if fc == 3:                                         # Read Holding Registers
                inicio, n = struct.unpack(">HH", pdu[1:5])
                if not 1 <= n <= 125 or inicio + n > len(self.hr):
                    return bytes([fc | 0x80, 0x02])             # excepción 02: dirección ilegal
                datos = struct.pack(f">{n}H", *self.hr[inicio:inicio + n])
                return bytes([fc, len(datos)]) + datos
            if fc == 5:                                         # Write Single Coil
                dir_, valor = struct.unpack(">HH", pdu[1:5])
                if dir_ >= len(self.co) or valor not in (0x0000, 0xFF00):
                    return bytes([fc | 0x80, 0x03])             # excepción 03: valor ilegal
                self.co[dir_] = valor == 0xFF00
                return pdu[:5]                                  # eco
            if fc == 6:                                         # Write Single Register
                dir_, valor = struct.unpack(">HH", pdu[1:5])
                if dir_ >= len(self.hr):
                    return bytes([fc | 0x80, 0x02])
                self.hr[dir_] = valor
                return pdu[:5]
        except struct.error:
            return bytes([fc | 0x80, 0x03])
        return bytes([fc | 0x80, 0x01])                         # excepción 01: función ilegal

    async def conexion(self, lector: asyncio.StreamReader, escritor: asyncio.StreamWriter) -> None:
        try:
            while True:
                mbap = await lector.readexactly(7)              # cabecera MBAP
                trans_id, proto, longitud, unidad = struct.unpack(">HHHB", mbap)
                pdu = await lector.readexactly(longitud - 1)
                resp = self.atender(pdu)
                escritor.write(struct.pack(">HHHB", trans_id, proto, len(resp) + 1, unidad) + resp)
                await escritor.drain()
        except (asyncio.IncompleteReadError, ConnectionResetError):
            pass
        finally:
            escritor.close()


async def planta() -> None:
    plc = MiniPLC()

    async def simular() -> None:
        nivel = 40.0
        while True:
            caudal = 25 + 10 * random.random()                   # m³/h
            nivel += 0.5 * (caudal / 50) - (1.2 if plc.co[0] else 0.0)
            nivel = min(max(nivel, 0.0), 100.0)
            plc.hr[0], plc.hr[1] = tags.float32_a_registros(nivel, "CDAB")
            plc.hr[2] = round(caudal / 50 * 27648)
            await asyncio.sleep(0.5)

    tarea = asyncio.create_task(simular())
    servidor = await asyncio.start_server(plc.conexion, HOST, PUERTO)
    print(f"Planta Modbus TCP escuchando en {HOST}:{PUERTO}")
    try:
        async with servidor:
            await servidor.serve_forever()
    finally:
        tarea.cancel()


async def scada(ciclos: int | None = None) -> list[dict]:
    cliente = AsyncModbusTcpClient(HOST, port=PUERTO)
    await cliente.connect()
    alarma = tags.AlarmaAlta(consigna=85, histeresis=5, retardo_on=1.0)
    ultimo_nivel = None
    historico: list[dict] = []
    t, n = 0.0, 0
    try:
        while ciclos is None or n < ciclos:
            rr = await cliente.read_holding_registers(0, count=3, device_id=DEV)
            if rr.isError():
                print("error de comunicación → calidad BAD")
            else:
                nivel = tags.registros_a_float32(rr.registers[0], rr.registers[1], "CDAB")
                caudal, q = tags.escalar(rr.registers[2], 0, 27648, 0.0, 50.0)
                activa = alarma.actualizar(t, nivel)
                # control on/off sencillo desde el SCADA (en la vida real lo haría el PLC)
                if nivel > 80:
                    await cliente.write_coil(0, True, device_id=DEV)
                elif nivel < 30:
                    await cliente.write_coil(0, False, device_id=DEV)
                if ultimo_nivel is None or abs(nivel - ultimo_nivel) > 1.0:   # banda muerta
                    ultimo_nivel = nivel
                    print(f"t={t:5.1f}s nivel={nivel:6.2f} %  caudal={caudal:5.1f} m³/h [{q}]"
                          f"  alarma HI={'ACTIVA' if activa else 'normal'}")
                historico.append({"t": t, "nivel": nivel, "caudal": caudal, "calidad": q})
            await asyncio.sleep(0.5)
            t += 0.5
            n += 1
    finally:
        cliente.close()
    return historico


async def _autoprueba() -> None:
    """Arranca planta y SCADA juntos unos segundos (para comprobar la instalación)."""
    servidor = asyncio.create_task(planta())
    await asyncio.sleep(1.0)
    h = await scada(ciclos=12)
    servidor.cancel()
    assert len(h) == 12 and all(0 <= r["nivel"] <= 100 for r in h)
    print("autoprueba OK")


if __name__ == "__main__":
    modo = sys.argv[1] if len(sys.argv) > 1 else "autoprueba"
    asyncio.run({"planta": planta, "scada": scada, "autoprueba": _autoprueba}[modo]())
