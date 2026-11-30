# Herramientas: LLM y SLM

## Dos entornos
| Entorno | Dónde | Para qué |
|---|---|---|
| **Local CPU** (`environment-cpu.yml`) | Mi PC (Windows: conda; o WSL) | M01–M06, M09–M14: PyTorch en CPU, mini-GPT, HF con modelos pequeños, RAG, agentes |
| **Clúster GPU de Ikerlan** (`requirements-gpu.txt`) | Clúster | M04 (opcional, más grande), M07–M09: fine-tuning LoRA/QLoRA, DPO, destilación |
| **Ollama / llama.cpp** | PC y Raspberry Pi | M06, M11–M13: inferencia cuantizada |

### Pendiente de averiguar sobre el clúster (anotar aquí)
- Gestor de colas (¿SLURM?), tipo de GPU y VRAM, cuotas, cómo se crean entornos (conda, módulos, contenedores), si hay salida a Hugging Face Hub o hay que cachear los modelos, y la política de datos (qué datos de Ikerlan se pueden usar).

## Instalación local (conda, ya instalado)
```bash
conda env create -f environment-cpu.yml
conda activate formacion-llm
python -c "import torch; print(torch.__version__, torch.cuda.is_available())"
```

## Instalación en el clúster
```bash
python -m venv ~/venvs/formacion-llm && source ~/venvs/formacion-llm/bin/activate
pip install -r requirements-gpu.txt     # instala torch con CUDA según la versión del clúster
```

## Chuleta
```bash
# Ollama
ollama pull <modelo>          # descargar un SLM (los tamaños 0.5B–4B caben en CPU)
ollama run <modelo>           # chat
ollama list / ollama ps       # modelos descargados / cargados
curl http://localhost:11434/api/generate -d '{"model":"<modelo>","prompt":"Hola"}'

# llama.cpp (M11)
llama-cli -m modelo-Q4_K_M.gguf -p "Hola" -n 64
llama-bench -m modelo-Q4_K_M.gguf          # tokens/s de prefill y decode
llama-quantize modelo-f16.gguf modelo-Q4_K_M.gguf Q4_K_M
```
```python
# Memoria aproximada de los pesos
def mem_pesos_gb(n_params, bits): return n_params * bits / 8 / 1e9
mem_pesos_gb(7e9, 4)   # 3.5 GB
# KV cache: 2 (K y V) · capas · cabezas_kv · dim_cabeza · tokens · batch · bytes
```
