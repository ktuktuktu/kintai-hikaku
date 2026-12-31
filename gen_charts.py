#!/usr/bin/env python3
"""棒グラフSVGを content/images/ に生成する(外部ライブラリ不要・ライト/ダーク対応)。"""
import html, pathlib
OUT = pathlib.Path(__file__).parent / "content" / "images"

def bar_svg(filename, title, desc, items, unit, fmt="{:,}"):
    W, LEFT, ROW, TOP = 720, 250, 40, 56
    maxv = max(v for _, v in items)
    H = TOP + ROW * len(items) + 36
    rows = []
    for i, (label, v) in enumerate(items):
        y = TOP + i * ROW
        w = (W - LEFT - 110) * v / maxv
        rows.append(f'<text x="{LEFT-12}" y="{y+22}" text-anchor="end" class="t">{html.escape(label)}</text>'
                    f'<rect x="{LEFT}" y="{y+6}" width="{w:.0f}" height="24" rx="4" class="b"/>'
                    f'<text x="{LEFT+w+8:.0f}" y="{y+23}" class="t">{fmt.format(v)}{unit}</text>')
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
<title id="t">{html.escape(title)}</title><desc id="d">{html.escape(desc)}</desc>
<style>.t{{font:14px system-ui,"Hiragino Sans","Noto Sans JP",sans-serif;fill:#1f2328}}.h{{font-weight:700;font-size:16px}}
.b{{fill:#0b5fff}}.n{{fill:#656d76;font-size:12px}}
@media(prefers-color-scheme:dark){{.t{{fill:#e6edf3}}.b{{fill:#58a6ff}}.n{{fill:#9198a1}}}}</style>
<text x="0" y="24" class="t h">{html.escape(title)}</text>
{''.join(rows)}
<text x="0" y="{H-10}" class="t n">確認日: 2026年12月23日 / 金額は税抜の目安。最新は公式サイトで確認してください。</text>
</svg>'''
    (OUT / filename).write_text(svg, encoding="utf-8")

def steps_svg(filename, title, desc, steps):
    W, ROW, TOP = 720, 62, 52
    H = TOP + ROW * len(steps) + 8
    rows = []
    for i, (head, sub) in enumerate(steps):
        y = TOP + i * ROW
        rows.append(f'<rect x="0" y="{y}" width="{W}" height="{ROW-10}" rx="8" class="c"/>'
                    f'<circle cx="32" cy="{y+26}" r="16" class="b"/><text x="32" y="{y+32}" text-anchor="middle" class="t w">{i+1}</text>'
                    f'<text x="62" y="{y+22}" class="t hb">{html.escape(head)}</text>'
                    f'<text x="62" y="{y+42}" class="t n">{html.escape(sub)}</text>')
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
<title id="t">{html.escape(title)}</title><desc id="d">{html.escape(desc)}</desc>
<style>.t{{font:14px system-ui,"Hiragino Sans","Noto Sans JP",sans-serif;fill:#1f2328}}.h{{font-weight:700;font-size:16px}}.hb{{font-weight:700}}
.w{{fill:#fff;font-weight:700}}.b{{fill:#0b5fff}}.c{{fill:rgba(127,127,127,.12)}}.n{{fill:#656d76;font-size:13px}}
@media(prefers-color-scheme:dark){{.t{{fill:#e6edf3}}.b{{fill:#58a6ff}}.w{{fill:#0d1117}}.n{{fill:#9198a1}}}}</style>
<text x="0" y="24" class="t h">{html.escape(title)}</text>
{''.join(rows)}
</svg>'''
    (OUT / filename).write_text(svg, encoding="utf-8")

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    bar_svg("cost-30.svg", "従業員30名の月額料金の目安(税抜)",
            "ジョブカン1機能6,000円、KING OF TIMEとfreee9,000円、マネーフォワード13,980円、ジョブカン4機能15,000円",
            [("ジョブカン(1機能)", 6000), ("KING OF TIME", 9000), ("freee勤怠管理Plus", 9000),
             ("マネーフォワード(ビジネス)", 13980), ("ジョブカン(4機能)", 15000)], "円")
    bar_svg("free-limit.svg", "無料プランで使える人数の上限",
            "HRMOS勤怠30名、キンクラ20名、ジョブカン・スマレジ・フリーウェイ各10名",
            [("ジョブカン勤怠管理", 10), ("スマレジ・タイムカード", 10), ("フリーウェイタイムレコーダー", 10),
             ("キンクラ", 20), ("HRMOS勤怠", 30)], "名", fmt="{}")
    bar_svg("cost-50.svg", "従業員50名の月額料金の目安(税抜)",
            "HRMOS勤怠5,000円、ジョブカン1機能10,000円、KING OF TIMEとfreee15,000円、マネーフォワード19,980円、ジョブカン4機能25,000円",
            [("HRMOS勤怠(基本+申請機能)", 5000), ("ジョブカン(1機能)", 10000), ("KING OF TIME", 15000),
             ("freee勤怠管理Plus", 15000), ("マネーフォワード(ビジネス)", 19980), ("ジョブカン(4機能)", 25000)], "円")
    bar_svg("cost-3y-30.svg", "従業員30名・3年間の総額の目安(税抜)",
            "ジョブカン1機能216,000円、KING OF TIMEとfreee324,000円、マネーフォワード503,280円、ジョブカン4機能540,000円",
            [("ジョブカン(1機能)", 216000), ("KING OF TIME", 324000), ("freee勤怠管理Plus", 324000),
             ("マネーフォワード(ビジネス・年払い)", 503280), ("ジョブカン(4機能)", 540000)], "円")
    steps_svg("select-steps.svg", "勤怠管理システムの選び方5ステップ",
              "勤務ルールの整理、打刻方法、勤務形態と法対応、給与ソフト連携、料金と無料トライアルの順に決める",
              [("自社の勤務ルールを書き出す", "始業・終業、休憩、残業、休暇、シフトの有無"),
               ("打刻方法を決める", "スマホ・PC・ICカード・顔認証・GPS のどれが現場で使えるか"),
               ("勤務形態と法対応を確認する", "変形労働時間制・フレックス、残業と有給5日のアラート"),
               ("給与ソフトとの連携を確認する", "CSV・API・同社連携のどれで取り込むか"),
               ("料金を試算し、無料トライアルで試す", "人数・機能・端末代を含めた総額で比べる")])
    print("charts generated")
