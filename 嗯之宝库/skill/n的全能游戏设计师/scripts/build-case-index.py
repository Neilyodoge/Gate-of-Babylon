"""Rebuild compact Markdown lookup pages from case headings; never edit the sources."""
from collections import defaultdict
from pathlib import Path
from urllib.parse import quote
import re

REF = Path(__file__).resolve().parents[1] / 'references'
OUT = REF / '案例查询'
SOURCES = [('案例', 'cases-and-talks.md'), ('核验档案', 'research-archive-2026-11.md')]
# Module -> design question -> cues in the description (never match the game name).
RULES = {
    '战斗': {
        '怎么选目标、是否补刀？': '留活 转火 集火 击杀 断头 断臂 瞄点 部位破坏 弱点 锁敌 仇恨 补刀 选敌',
        '何时出招或反制？': '招架 格挡 闪避 反击 破防 出招 攻击窗口 弹反 受击 连招 打断 近战 走位',
        '武器和遭遇怎样改变打法？': '武器 弹药 枪械 火力 战斗 首领 敌人 交火 射击 潜行 站位 炮塔'},
    '合作与多人': {
        '谁决策、谁执行、谁在等？': '双人 合作 队友 换岗 分工 沟通 互助 救援 两人 岗位 接力 代做',
        '对抗和组队如何影响参与？': '联机 多人 对手 匹配 追分 对局 组队 竞技 对战 入侵'},
    '成长与构筑': {
        '升级或解锁会改变哪些选择？': '升级 成长 解锁 养成 等级 传承 境界 修为 资质 武学 突破 传功',
        '组合是可用选择还是纸面组合？': '构筑 词条 配装 套装 卡组 流派 天赋 加点 技能树 装备 联动'},
    '经济与经营': {
        '玩家为什么花、留或冒险？': '资源 消耗 货币 收益 奖励 掉落 库存 交易 价格 成本 战利品 负重 拾取',
        '自动化省下哪一步？': '自动化 生产 供应 经营 种植 搬运 建造 管理 产能 物流 采集'},
    '关卡与探索': {
        '玩家能找到路和目标吗？': '路线 路径 导航 地标 地图 门控 探索 捷径 回访 寻路 空间 房间',
        '失败后从哪儿再来？': '重试 重开 存档 检查点 重玩 回档 退出 复活 撤离 重置 续关'},
    '解谜与信息': {
        '发现线索后能推出下一步吗？': '线索 谜题 解谜 推理 证据 调查 答案 参照系 密码',
        '玩家看得见并理解系统状态吗？': '预览 预判 提示 可读 反馈 图标 标记 显示 可见 教程 界面 引导'},
    '叙事与角色': {
        '选择是否留下可辨认的后果？': '分支 结局 叙事 剧情 对话 道德 剧透 台词 选择后果',
        '角色关系怎样进入玩法？': '信赖 好感 关系 忠诚 声望 阵营 同伴 恋爱 羁绊'},
    '操作与可进入性': {
        '输入和设备改变了什么？': '输入 按键 操作量 手柄 控制器 镜头 触屏 键位 移植 辅助瞄准',
        '难度选项解决了哪类阻碍？': '难度 容错 辅助模式 可进入 无障碍 时间压力 限时 惩罚'},
}

def save(name, lines):
    (OUT / (name + '.md')).write_text('\n'.join(lines).rstrip() + '\n', encoding='utf-8')

def esc(s):
    return s.replace('[', r'\[').replace(']', r'\]')

def page(name):
    return f'[{name}]({name}.md)'

def main():
    OUT.mkdir(exist_ok=True)
    entries = []
    topics = defaultdict(list)
    works = defaultdict(list)
    for kind, filename in SOURCES:
        for line in (REF / filename).read_text(encoding='utf-8-sig').splitlines():
            if not line.startswith('### '):
                continue
            h = line[4:].strip()
            label = re.sub(r'^\d{4}-\d\d-\d\d[｜| ]+', '', h)
            names = list(dict.fromkeys(re.findall(r'《([^》]+)》', label)))
            subject = re.sub(r'《[^》]+》', '', label)
            anchor = ''.join(quote(c, safe='') if c in ' #%()[]<>' else c for c in h)
            link = f'[{esc(label)}](../{filename}#{anchor})'
            row = f'- {kind}：{link}'
            for name in names or ['未具名／跨作品']:
                works[name].append(row)
            matches = []
            for mod, groups in RULES.items():
                scores = [(sum(k in subject for k in words.split()), q) for q, words in groups.items()]
                score, q = max(scores)
                if score:
                    matches.append((score, mod, q))
            for _, mod, q in sorted(matches, reverse=True)[:2]:
                topics[mod,q].append(row)
            entries.append(bool(matches))
    back = '[返回查询目录](目录.md)'
    index = ['# 策划案例查询', '', '按问题选下面一个模块，在模块页搜具体词；知道作品名就走作品目录。点击条目跳到原资料的小节；若阅读器不支持中文标题跳转，在原文搜索链接文字。案例与核验档案分别保留，不能当作两份独立证据。', '', '## 按机制问题', '']
    for mod, groups in RULES.items():
        lines = [f'# {mod}', '', back, '', '标题归类只提供检索线索；结论和适用条件以原文为准。']
        for q in groups:
            lines.extend(['', '## '+q, '', *topics[mod,q]])
        save(mod, lines)
        index.append(f'- {page(mod)}：' + ' / '.join(groups))
    index.extend(['', '## 按作品', '', '在下列作品页搜索中英文名（保留原题写法）；也可以在整个“案例查询”文件夹全文搜索。', ''])
    buckets = defaultdict(list)
    for name in sorted(works, key=str.casefold):
        c = name[0].upper()
        bucket = ('作品-A至F' if c <= 'F' else '作品-G至M' if c <= 'M' else '作品-N至S' if c <= 'S' else '作品-T至Z') if 'A' <= c <= 'Z' else '作品-中文数字及其他'
        buckets[bucket].append(name)
    for bucket, names in sorted(buckets.items()):
        lines = ['# '+bucket, '', back]
        for name in names:
            lines.extend(['', '## '+name, '', *works[name]])
        save(bucket, lines)
        index.append('- '+page(bucket))
    index.extend(['', '## 收录与维护', '', f'收录两份来源的全部 {len(entries)} 个三级标题（含同作品不同轮次）。其中 {sum(entries)} 个按题名命中机制词，列入至多两个模块；其余 {entries.count(False)} 个可通过作品页找到。机制分类是自动生成的检索提示，未逐篇复核，也不代表知识点数量。', '', '新增资料后从本技能目录运行 `python -X utf8 scripts/build-case-index.py` 刷新。新增月档时在脚本 SOURCES 登记；需要精选对照时维护上一级机制索引，不手改生成页。'])
    save('目录', index)
    print(len(entries),sum(entries),entries.count(False))

if __name__ == '__main__':
    main()
