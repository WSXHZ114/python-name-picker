# Python 随机点名器

一个用 Python 写的控制台随机点名程序，支持作弊配置和抽取次数记录。

## 项目简介

这是一个 Python 练习项目，由同名的 Java 版本（[java-name-picker](https://github.com/WSXHZ114/java-name-picker)）移植而来，用于随机抽取名单中的名字。
支持从文件读取名单、记录抽取次数，以及通过配置文件指定第几次抽取特定前缀的名字。

## 功能特性

- 从 `Names.txt` 读取名单，格式为 `姓名-性别-年龄`
- 每次运行随机抽取一个名字
- 自动记录抽取次数到 `Name-Count.txt`，从 0 开始
- 支持作弊：通过 `Name-Cheating.txt` 指定第几次抽取某个前缀的名字（需要手动创建文件）
- 数据文件自动在程序所在目录创建，源码运行和 exe 运行都能用

## 环境要求

- 方式二（exe）：Windows 系统，不需要安装 Python
- 方式一（源码）：Python 3.8 或更高版本
- 文本文件统一使用 **UTF-8** 编码保存（否则中文姓名可能显示乱码）

## 仓库结构

```
python-name-picker/
├─ Main.exe          # 打包好的可执行程序（方式二）
├─ run.bat           # 启动脚本，双击即可运行
├─ src/
│  └─ Main.py        # 源代码（方式一）
├─ .gitignore
└─ README.md
```

## 文件说明

| 文件名 | 作用 | 格式示例 |
|---|---|---|
| `Names.txt` | 名单文件 | `李强-男-22` |
| `Name-Count.txt` | 抽取次数记录 | `2` |
| `Name-Cheating.txt` | 作弊配置（可选） | `3/李` |

> `Names.txt` 每行一个信息，用 `-` 分隔三段信息，三段都不能为空。
> 抽取时按第一段（姓名）为准，不满足格式的行会被自动跳过。
> 注意：Python 版的名单文件叫 `Names.txt`，比 Java 版的 `Name.txt` 多一个 `s`。

## 使用方法

### 方式一：运行源码

1. 用 PyCharm 打开项目，确认 Python 解释器已配置
2. 运行 `src/Main.py`
3. 第一次运行会自动创建 `Names.txt`、`Name-Count.txt`
4. 在 `Names.txt` 中填入名单，每行一个，格式为 `姓名-性别-年龄`
5. 再次运行即可抽取

也可以在命令行执行：

```bash
python src/Main.py
```

### 方式二：运行打包好的 exe（推荐）

1. 下载本仓库（Code → Download ZIP，或者 `git clone`）
2. 双击 `run.bat` 即可运行
3. 第一次运行会在 `Main.exe` 同目录创建 `Names.txt`、`Name-Count.txt`
4. 在 `Names.txt` 中填入名单，每行一个，格式为 `姓名-性别-年龄`
5. 再次双击 `run.bat` 即可抽取

> 也可以直接双击 `Main.exe`，但程序输出完窗口会立即关闭，看不到抽取结果，所以推荐用 `run.bat`（里面带有 `pause`）。

## 运行效果（首次运行后在 Names.txt 写入内容）

```
第一次：
$ python src/Main.py
已创建Names文件，请补充内容
已创建Name-Count并初始化

第二次：
$ python src/Main.py
张伟-男-21

第三次：
$ python src/Main.py
李娜-女-20
```

`Name-Count.txt` 会同步累加，记录已经抽了多少次。

## 作弊配置说明

在 `Name-Cheating.txt` 中按 `次数/姓名前缀` 的格式写入一行配置：

```
3/李
```

表示第 3 次抽取时，从所有姓李的人里随机抽一个。

- 程序只读取该文件的**第一行**
- 如果指定次数到了，但名单里没有匹配前缀的人，会输出 `没有'李'`
- 如果次数位置填的不是数字，程序会把配置重置为 `null` 并退出
- 不创建该文件时，作弊功能关闭

### 核心原理

- `getBaseDir()`：判断程序是 exe 运行还是源码运行，从而定位到正确的数据文件目录
- 计数器：`Name-Count.txt` 里存的是"已经抽过的次数"，所以第 N 次抽取时该值为 `N-1`
- 作弊触发条件：`currentCount + 1 == 指定次数`

## 常见问题

**Q：双击 `Main.exe` 后窗口一闪而过？**

A：直接运行 exe 时，程序输出完就退出，窗口会跟着关闭。请双击 `run.bat`，它会在程序结束后暂停，方便查看结果。

**Q：中文姓名显示为乱码？**

A：请确认 `Names.txt`、`Name-Count.txt`、`Name-Cheating.txt` 都使用 UTF-8 编码保存。

**Q：名单写好了却什么都没输出？**

A：请检查 `Names.txt` 的每一行是否都是 `姓名-性别-年龄` 三段且都不为空，格式不对的行会被跳过；如果一行有效数据都没有，程序会直接退出。

**Q：计数器怎么重置？**

A：把 `Name-Count.txt` 的内容改成 `0` 即可；删除该文件后重新运行，程序也会重新初始化。
