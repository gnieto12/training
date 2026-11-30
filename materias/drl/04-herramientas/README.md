# Herramientas: DRL

## Entorno
Reutiliza el entorno de LLM (`formacion-llm`, que ya trae PyTorch CPU) y añade lo de RL:
```bash
conda activate formacion-llm
pip install -r requirements.txt
```
- M01–M03: solo **NumPy** (laboratorios numéricos), así que pueden empezar ya.
- M04 en adelante: PyTorch + Gymnasium + CleanRL. Para entrenamientos largos o con muchas semillas, el **clúster GPU** (o CPU con entornos vectorizados: en RL pequeño la CPU suele bastar).

## Mi código previo
En tu carpeta personal vi carpetas como `DRL_clean`, `demo_offloading` y `Rasp_offloading` (no las he abierto). Si quieres usarlas en M04 (portarlas a PyTorch) y en el proyecto, conéctalas a la sesión cuando llegue el momento.

## Chuleta
```python
import gymnasium as gym
envs = gym.vector.SyncVectorEnv([lambda: gym.make("CartPole-v1") for _ in range(8)])
obs, info = envs.reset(seed=0)
# rliable: IQM e intervalos bootstrap
from rliable import library as rly, metrics
iqm = lambda x: np.array([metrics.aggregate_iqm(x)])
puntos, ics = rly.get_interval_estimates({"PPO": scores}, iqm, reps=2000)   # scores: (n_semillas, n_tareas)
```
Checklist de depuración (M04): sobreajustar un entorno trivial · comprobar la escala de las ventajas · registrar entropía, KL y fracción de clip · valor explicado del crítico · 3 semillas antes de concluir nada.
