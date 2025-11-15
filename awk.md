awk 是一个强大的文本处理工具，主要用于文本扫描和模式匹配。下面我会详细介绍 awk 的基本用法和常见场景。

基本语法
bash
awk 'pattern {action}' filename
工作原理
逐行读取输入文件

对每一行按字段进行分割（默认以空格/tab分隔）

检查是否匹配 pattern

如果匹配，执行 {action}

内置变量
变量	说明
$0	整行内容
$1, $2, ...	第1、2...个字段
NF	当前行的字段数量
NR	当前行号
FS	字段分隔符（默认空格）
OFS	输出字段分隔符（默认空格）
常用示例
1. 基本打印
bash
# 打印整个文件
awk '{print}' file.txt

# 打印第一列
awk '{print $1}' file.txt

# 打印第一列和第三列
awk '{print $1, $3}' file.txt
2. 条件过滤
bash
# 打印第一列大于10的行
awk '$1 > 10' file.txt

# 打印包含"error"的行
awk '/error/' file.txt

# 打印第二列为"root"的行
awk '$2 == "root"' file.txt
3. 使用内置变量
bash
# 打印行号和整行内容
awk '{print NR, $0}' file.txt

# 打印每行的字段数量
awk '{print NF}' file.txt

# 打印最后一列
awk '{print $NF}' file.txt
4. BEGIN 和 END 模式
bash
# 在开始前执行
awk 'BEGIN {print "开始处理文件"} {print $0} END {print "处理结束"}' file.txt

# 计算行数
awk 'END {print NR}' file.txt

# 计算总和（假设第一列是数字）
awk '{sum += $1} END {print sum}' file.txt
5. 字段分隔符
bash
# 指定冒号为分隔符
awk -F: '{print $1}' /etc/passwd

# 使用多个分隔符
awk -F'[:,]' '{print $1, $2}' file.txt

# 设置输出分隔符
awk 'BEGIN {OFS="---"} {print $1, $2}' file.txt
6. 字符串操作
bash
# 字符串连接
awk '{print $1 "-" $2}' file.txt

# 字符串长度
awk '{print length($1)}' file.txt

# 子字符串
awk '{print substr($1, 1, 3)}' file.txt
7. 数学运算
bash
# 计算平均值
awk '{sum += $1; count++} END {print sum/count}' file.txt

# 最大值
awk 'NR==1 {max=$1} $1>max {max=$1} END {print max}' file.txt
8. 流程控制
bash
# if 语句
awk '{if ($1 > 10) print "大于10:", $0; else print "小于等于10:", $0}' file.txt

# for 循环
awk '{for(i=1;i<=NF;i++) print "字段" i ":", $i}' file.txt
实用案例
分析日志文件
bash
# 统计不同IP的访问次数
awk '{ip_count[$1]++} END {for(ip in ip_count) print ip, ip_count[ip]}' access.log
处理CSV文件
bash
# 处理逗号分隔的文件
awk -F, '{print $2, $3}' data.csv
系统监控
bash
# 查看内存使用前10的进程
ps aux | awk '{print $4, $11}' | sort -nr | head -10
高级用法
自定义函数
bash
awk '
function myfunc(x) {
    return x * 2
}
{print myfunc($1)}
' file.txt
多文件处理
bash
awk '{print FILENAME, NR, $0}' file1.txt file2.txt
数组使用
bash
# 词频统计
awk '{for(i=1;i<=NF;i++) words[$i]++} END {for(w in words) print w, words[w]}' file.txt
这些是 awk 的基本和常用用法。awk 功能非常强大，可以处理复杂的文本处理任务，是 Linux 系统管理和数据处理中不可或缺的工具。
