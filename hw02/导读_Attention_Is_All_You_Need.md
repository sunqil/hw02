# 导读：Attention Is All You Need

论文标题：Attention Is All You Need  
出处：NeurIPS 2017  
使用的大模型：DeepSeek

---

## 1 研究背景与动机

传统的自然语言处理模型通常使用循环神经网络（RNN）或卷积神经网络（CNN）进行序列建模。然而，这些模型在处理长序列时效率较低，并且难以捕获长距离依赖关系。为了解决这些问题，Vaswani 等人在论文《Attention Is All You Need》中提出了一种新的模型结构——Transformer。

Transformer 模型完全基于注意力机制构建，不再依赖循环结构，因此能够显著提高并行计算能力，并在机器翻译任务中取得更好的效果。

---

## 2 核心方法

Transformer 模型由 Encoder 和 Decoder 两部分组成，每个部分由多个层堆叠而成。模型的核心是 Self-Attention 机制，它可以捕获序列中不同位置之间的关系。

![Transformer结构](figures/fig1.png)

图1 Transformer整体架构。

---

## 3 Attention机制

Self-Attention 通过 Query、Key、Value 三个向量计算注意力权重，从而获得新的表示。

![Attention结构](figures/fig2.png)

图2 Scaled Dot-Product Attention。

---

## 4 Multi-Head Attention

为了提高模型表达能力，Transformer 使用多头注意力机制，使模型能够同时关注不同的语义信息。

![MultiHead](figures/fig3.png)

图3 Multi-Head Attention结构。

---

## 5 实验结果

论文在 WMT 2014 英德翻译任务上进行了实验，结果表明 Transformer 在翻译质量和训练效率方面均优于传统的 RNN 模型。

---

## 6 论文贡献

1. 提出了 Transformer 架构  
2. 引入 Self-Attention 机制  
3. 提出了 Multi-Head Attention  
4. 显著提高机器翻译性能  

---

## 7 个人总结

Transformer 模型是现代大语言模型的重要基础结构，目前 GPT、BERT 等模型都基于 Transformer 架构，因此该论文具有非常重要的研究价值。