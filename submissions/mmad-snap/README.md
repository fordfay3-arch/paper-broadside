## 一句话标题
没回答也可能被判对：MMAD评分器把banana匹配成Yes.

## 一分钟读懂
MMAD测多模态模型看工业图片判断异常。选择题本应看模型选了什么。公开评分代码在解析不到选项时，用字符相似度把整句回答硬配到最近选项且阈值0。于是banana与Yes.、No.相似度都0，仍返回排第一的Yes.。这不证明原论文分数全错，只说明不合规回答会被制造判定，读分须看解析失败率。

## 原说法
MMAD论文报告39672道选择题的准确率，GPT-4o平均74.9%。后续审计称其评分器调用get_close_matches(response, options, cutoff=0.0)。

## 动手核对
运行evidence/repro.py。输入banana，选项Yes.和No.，先算相似度，再看cutoff=0返回什么；对照输入No应返回No.。点击揭晓前先猜banana会弃权还是被判Yes.。

## 核对结果
实测banana相似度[0.0,0.0]仍返回Yes.；The object is a nail.返回Yes.（0.24对0.167）；No返回No.。零阈值不弃权，平局偏向首选项。

## 证据边界
这是最小样例实测，非全量重跑。原模型多按格式答字母时影响小；后续审计称不合规模型换规则可差21-22点。不能据此断言造假或排名必变。

## 来源定位
https://proceedings.iclr.cc/paper_files/paper/2025/hash/d91ffbe9c126765755ff52d36b715683-Abstract-Conference.html ICLR2025摘要39672题74.9%
https://arxiv.org/pdf/2611.03377 后续审计MMAD评分器cutoff=0
https://github.com/jam-cc/MMAD 官方代码仓库入口

## 调查记录
2027-01-01访问。协议核查：MITNC-1.0仅排除Anthropic/Claude，本工具为Meta Muse Spark，属独立第三方非Anthropic用途，未提交PR。主张：零阈值匹配制造判定。反证检查：正常对照No正确返回；若模型全合规则不触发。未全量跑MMAD、未核官方仓库逐行提交哈希，官方代码路径以审计论文转述为准，投稿前须Fan人工核对。GenUI步骤：1展示banana与两选项 2读者猜弃权/Yes/No 3揭晓相似度与返回 4对照No。证据卡（可单独分享）：MMAD选择题评分器在解析失败时以cutoff=0硬配选项；banana与Yes./No.相似度均为0仍判Yes.，平局偏首选项。影响限于不合规回答，不证明原分数造假；来源见上。附件evidence/repro.py与output.txt为自写复算，可公开。目标分支：待Fan确认后在个人Fork新建分支向stlin256/paper-broadside:main发Draft PR，现未公开。
