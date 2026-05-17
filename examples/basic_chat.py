# 最小示例：5 行运行 CBE Agent
from cbe_agent import CBEAgent
agent = CBEAgent()
print(agent.chat("1+1等于几？"))

# 注册自定义工具
def search(args):
    return f"搜索结果: {args}"
agent.register_tool("search", search)
print(agent.chat("搜索：量子计算最新进展"))
