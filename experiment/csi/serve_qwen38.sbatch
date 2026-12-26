#!/bin/bash
#SBATCH -J qwen38-vllm
#SBATCH -p gpu_csi
#SBATCH --gres=gpu:nvidia_a100:1
#SBATCH --cpus-per-task=8
#SBATCH --mem=96G
#SBATCH -t 1-00:00:00
#SBATCH -o %x-%j.out

source /projects/wmi_conda/anaconda/2025.12-1/etc/profile.d/conda.sh
conda activate sonata

MODEL=${MODEL:?set MODEL to the local Qwen3.8-27B weights directory}
PORT=$((20000 + SLURM_JOB_ID % 10000))
URL="http://$(hostname -f):$PORT/v1"
echo "$URL" > "$SLURM_SUBMIT_DIR/endpoint.txt"
export VLLM_API_KEY=$(cat ~/.config/sonata/vllm_key)

echo "== env"; hostname; date -Is
nvidia-smi --query-gpu=name,memory.total,driver_version \
  --format=csv
pip list 2>/dev/null | grep -E "^(vllm|torch|transformers) "
echo "VLLM_BATCH_INVARIANT=${VLLM_BATCH_INVARIANT:-0}"

exec vllm serve "$MODEL" \
  --served-model-name qwen/qwen3.8-27b \
  --dtype bfloat16 \
  --language-model-only \
  --max-model-len 16384 \
  --gpu-memory-utilization 0.92 \
  --max-logprobs 20 \
  --logprobs-mode raw_logprobs \
  --no-enable-prefix-caching \
  --seed 0 \
  --host 0.0.0.0 --port "$PORT"
