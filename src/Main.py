import sys
from pathlib import Path
import random


def getBaseDir() -> Path:
    # 判断工作路径
    # 1. exe程序
    if getattr(sys, 'frozen', False):
        return Path(sys.executable).resolve().parent
    # 2. PyCharm
    return Path(__file__).resolve().parent


def resetCountFile(nameCountFile):
    # 抽取方法，方便调用
    print("加载Name-Count时失败，已初始化默认为0开始")
    with open(nameCountFile, "w", encoding="utf-8") as currentCountWriter:
        currentCountWriter.write("0")
    sys.exit(0)


def start(nameList, basedir, nameCountFile):
    # 检测加到内存中的名字清单是否为空
    # 如果是，那么就退出程序 并提示"加载Name文件时失败"
    if not nameList:
        print("加载Name文件时失败")
        sys.exit(0)
    # 根据工作目录设置文件路径（作弊文件）
    cheatConfigFile = basedir / "Name-Cheating.txt"
    cheatConfigLine = ""
    # 检测作弊文件是否存在
    # 如果存在就读取第一行的内容
    # 不存在就什么也不动，没有提示（用户需要手动创建）
    if cheatConfigFile.exists():
        with open(cheatConfigFile, "r", encoding="utf-8") as f:
            cheatConfigLine = f.readline().strip()
    countLine = ""
    with open(nameCountFile, "r", encoding="utf-8") as f:
        countLine = f.readline().strip()

    # 初始化值
    # cheatAtCount：作弊文件内的指定计数（默认为0）
    # currentCount：默认的计数器（默认为0）
    # cheatEnabled：作弊是否开启的标志（默认为失败）
    # cheatNameFound：名字是否找到的标志（默认为失败）
    cheatAtCount = 0
    currentCount = 0
    cheatEnabled = False
    cheatNameFound = False
    # 检测作弊功能是否开启方案：
    if cheatConfigLine:
        if "/" in cheatConfigLine:
            parts = cheatConfigLine.split("/")
            if len(parts) >= 2 and parts[1].strip():
                cheatEnabled = True
    if not countLine:
        # 计数器为null或为空时
        # 调用resetCountFile方法初始化值并退出程序
        resetCountFile(nameCountFile)
    else:
        try:
            # 尝试将默认计数器的值转为int类型，为负数时将初始化默认
            # 报错时调用resetCountFile方法初始化值并退出程序
            currentCount = int(countLine)
            if currentCount < 0:
                print("提示：计数器不能为负数")
                resetCountFile(nameCountFile)
        except (ValueError, TypeError):
            resetCountFile(nameCountFile)
    if cheatEnabled:
        # 按'/'切割字符串
        splits = cheatConfigLine.split("/")
        strCount = splits[0].strip()  # 为计数
        strName = splits[1].strip()  # 为名字

        if not strCount:
            # 如果为空时赋值-1，执行不到（作为作弊依据）
            # 应为任何大于零的数+1都不可能等于-1
            # 为什么不可能大于零？因为在60行时已经判断了
            cheatAtCount = -1
        else:
            try:
                cheatAtCount = int(strCount)
            except ValueError:
                print("加载Name-Cheating时失败，已初始化默认为null")
                with open(cheatConfigFile, "w", encoding="utf-8") as cheatConfigFileWriter:
                    cheatConfigFileWriter.write("null")
                sys.exit(0)
        # +1是为了符合用户使用习惯
        if (currentCount + 1 == cheatAtCount):
            # 创建集合，后续添加合适的名字
            # （同姓时就可以随机抽选）
            matchedNames = []
            for name in nameList:
                if name.startswith(strName):
                    cheatNameFound = True
                    matchedNames.append(name)
            if not cheatNameFound:
                # 推荐写法：print(f"没有'{strName}'")
                print("没有" + "'" + strName + "'")
                currentCount = currentCount + 1
            else:
                # 在集合里面随机抽取一个名字
                # （同姓时就可以随机抽选）
                print(random.choice(matchedNames))
                currentCount = currentCount + 1
        else:
            print(random.choice(nameList))
            currentCount = currentCount + 1
        with open(nameCountFile, "w", encoding="utf-8") as nameCountFileWriter:
            nameCountFileWriter.write(str(currentCount))
    else:
        print(random.choice(nameList))
        currentCount = currentCount + 1
        with open(nameCountFile, "w", encoding="utf-8") as nameCountFileWriter:
            nameCountFileWriter.write(str(currentCount))


def main():
    # 创建一个集合。后续存放名字信息
    nameList = []
    # 调用方法，获取工作目录。后续创建及检测文件时使用
    basedir = getBaseDir()
    # 根据工作目录设置文件路径（名字信息，计数器）
    namesFile = basedir / "Names.txt"
    nameCountFile = basedir / "Name-Count.txt"
    # 名字信息是否加载成功的标签，默认为加载失败
    namesFileLoaded = False
    # 检测名字文件是否存在
    # 如果存在就把名字信息设置为加载成功
    # 不存在则创建新的文件
    if not namesFile.exists():
        namesFile.touch()
    else:
        namesFileLoaded = True
    # 如果名字信息加载成功，就获取所有的信息并筛选，再根据规则添加至内存中
    # 如果名字信息加载失败，则提示"已创建Name文件，请补充内容"
    #                     （在99行时已经创建成功，但没有提示）
    if namesFileLoaded:
        with open(namesFile, "r", encoding="utf-8") as namesFileReader:
            for line in namesFileReader:
                parts = line.strip().split("-")
                if len(parts) == 3:
                    part1, part2, part3 = parts[0].strip(), parts[1].strip(), parts[2].strip()
                    if part1 and part2 and part3:
                        nameList.append(f"{part1}-{part2}-{part3}")
    else:
        print("已创建Names文件，请补充内容")
    # 检测计数器文件是否存在
    # 如果存在就开始运行点名方法
    # 不存在则创建新的文件并初始化，随后退出程序
    if nameCountFile.exists():
        if not nameList:
            sys.exit(0)
        start(nameList, basedir, nameCountFile)
    else:
        with open(nameCountFile, "w", encoding="utf-8") as nameCountFileWriter:
            nameCountFileWriter.write("0")
        print("已创建Name-Count并初始化")


if __name__ == '__main__':
    main()
