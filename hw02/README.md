配置 API Key：

PowerShell：
$env:DEEPSEEK_API_KEY="sk-2ce6d9f49b2d4e3cbf33ff5a7bbea0be"
# hw02 作业说明

## 任务一：论文导读

论文标题：Attention Is All You Need  
会议：NeurIPS 2017  

导读由大模型生成并人工修改，配图来自论文并手动插入。

文件：
导读_Attention_Is_All_You_Need.md

---

## 任务二：Chatbot 示例

本项目使用 Python 调用 DeepSeek API 实现简单问答机器人。

### 安装依赖

pip install -r requirements.txt

### 配置 API Key

PowerShell：

$env:DEEPSEEK_API_KEY="你的APIKey"

### 运行

python chatbot_deepseek.py

### 示例

输入：

什么是人工智能

输出：

人工智能是研究如何让计算机模拟人类智能的技术。
