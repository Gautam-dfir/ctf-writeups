# Month 2: Deep Learning & LLM Internals

> **Build status:** the syllabus below is final; detailed daily lessons (17-section format), labs, quizzes and the monthly exam are produced in **Batch 2** (see [MANIFEST](../MANIFEST.md)).

**Prerequisite:** Gate G1 (Month 1 exam + P1) · see [Prerequisites.md](../Prerequisites.md).  
**Project:** [P2](../Projects/Project-02-Local-LLM-RAG.md) · **Gate:** G2 LLM literate: Month-2 exam, P2 RAG answers with citations from your own documents

## Weekly outcomes

| Week | Theme | Core outcomes | Labs / platforms | Deliverable |
|---|---|---|---|---|
| 5 | Neural networks & PyTorch | Activations, forward/backprop, autograd; PyTorch training loop; safe model loading | PyTorch tutorials, micrograd | MNIST MLP ≥97% in PyTorch |
| 6 | CNNs, RNNs, NLP basics, embeddings | Convolutions; sequence models; TF-IDF; embeddings and cosine similarity | CNN on MNIST/CIFAR-10 (CPU) | Text classifier + embedding explorer |
| 7 | Tokenization, attention, transformers | BPE; scaled dot-product attention; transformer block; causal masking; tiny GPT | minbpe, nanoGPT (CPU) | Char-level GPT trained on CPU |
| 8 | LLM lifecycle, inference, RAG | Pretraining → SFT → RLHF/DPO; chat templates; sampling; quantization; RAG + vector DB | Ollama/llama.cpp, Chroma, **P2** | **P2** local LLM + RAG app |

## Day-by-day syllabus

**Week 5: Neural networks & PyTorch**
- D25 Neurons, layers, activations (ReLU/sigmoid/tanh/GELU/softmax); why non-linearity
- D26 Forward propagation in matrix form; computational graphs
- D27 Backpropagation & automatic differentiation (micrograd walkthrough)
- D28 PyTorch fundamentals: tensors, autograd, `nn.Module`, `Dataset`/`DataLoader`
- D29 PyTorch training loop: optimizers (SGD, Adam), batches, epochs, checkpoints; `torch.load` safety
- D30 Review · Quiz 5 · Challenge: MNIST MLP ≥97% test accuracy on CPU

**Week 6: CNNs, RNNs, NLP fundamentals**
- D31 Convolutions, pooling, feature maps; CNN on MNIST/CIFAR-10 (CPU)
- D32 Regularization in deep nets: dropout, batch norm, augmentation; CPU vs GPU training
- D33 Sequences: RNN/LSTM intuition, vanishing gradients, why transformers replaced them
- D34 NLP fundamentals: text cleaning, bag-of-words, TF-IDF; a spam classifier
- D35 Embeddings: word2vec intuition, embedding geometry, cosine similarity search
- D36 Review · Quiz 6 · Challenge: semantic search over a security-advisory corpus

**Week 7: Tokenization, attention, transformers**
- D37 Tokenization: BPE, vocabularies, special/control tokens; Unicode and tokenizer security
- D38 Attention: queries, keys, values; scaled dot-product attention by hand
- D39 Self-attention, multi-head attention, positional encodings
- D40 The transformer block: residuals, LayerNorm, MLP; encoder vs decoder; causal masking
- D41 Build a tiny GPT on CPU (character-level)
- D42 Review · Quiz 7 · Challenge: explain and modify your tiny GPT's attention mask

**Week 8: LLM lifecycle, inference, RAG**
- D43 Pretraining: next-token prediction, data, scaling, memorization
- D44 Fine-tuning, instruction tuning, LoRA/QLoRA; chat templates and role tokens
- D45 RLHF, reward models, DPO, Constitutional AI: what "safety training" changes and what it cannot
- D46 Inference: logits, temperature, top-k/top-p, context windows, KV cache, quantization (GGUF); Ollama & llama.cpp
- D47 RAG architecture & vector databases: chunking, embedding, retrieval, prompting with context
- D48 Month-2 exam · Project 2 delivery

## Where to start before the lessons are published
Use the ⭐ resources tagged for these weeks in the [Resource Library](../Resource-Library/README.md) and the papers for these weeks in the [reading program](../Research-Papers/README.md). Follow the [lab rules of engagement](../Practical-Labs/README.md#lab-rules-of-engagement-read-once-follow-always).
