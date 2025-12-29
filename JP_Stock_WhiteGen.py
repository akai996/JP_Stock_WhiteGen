import requests
from bs4 import BeautifulSoup
import random
import os
import time

class JapanStockWhiteGen:
    def __init__(self):
        self.headers = {
            "User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1",
            "Accept-Language": "ja-JP,ja;q=0.9"
        }
        # 日本金融合规专用样式
        self.template = """
        <!DOCTYPE html>
        <html lang="ja">
        <head>
            <meta charset="UTF-8"><title>{title}</title>
            <style>
                body {{ font-family: "Hiragino Sans", Meiryo, sans-serif; line-height: 1.8; color: #333; background: #f0f2f5; margin: 0; }}
                .main-wrap {{ max-width: 850px; margin: 30px auto; background: #fff; padding: 50px; box-shadow: 0 10px 30px rgba(0,0,0,0.05); border-radius: 4px; }}
                .top-label {{ background: #1a365d; color: #fff; display: inline-block; padding: 2px 12px; font-size: 13px; margin-bottom: 20px; }}
                h1 {{ font-size: 26px; color: #1a365d; border-bottom: 2px solid #1a365d; padding-bottom: 15px; }}
                h2 {{ font-size: 20px; color: #2c5282; background: #f8fafc; padding: 10px 15px; border-left: 6px solid #1a365d; margin-top: 40px; }}
                p {{ margin-bottom: 20px; text-align: justify; }}
                .disclaimer {{ background: #fff5f5; border: 1px solid #feb2b2; padding: 20px; font-size: 13px; margin-top: 50px; color: #c53030; }}
            </style>
        </head>
        <body>
            <div class="main-wrap">
                <div class="top-label">投資戦略レポート 2025</div>
                <h1>{title}</h1>
                <div style="color:#718096; font-size:14px; margin-bottom:30px;">発行日: 2025年12月29日 | 証券市場分析チーム</div>
                {content}
                <div class="disclaimer">
                    <strong>【免責事項】</strong><br>
                    本レポートは情報提供のみを目的としており、特定の銘柄の売買を推奨するものではありません。株式投資には価格変動リスクがあり、元本を割り込む可能性があります。取引に際しては「契約締結前交付書面」を熟読し、ご自身の判断で行ってください。
                </div>
            </div>
        </body>
        </html>
        """

    def fetch_jp_content(self, keyword):
        """抓取日本财经站点的摘要内容"""
        print(f"🔍 正在检索日本市场关键词: {keyword}...")
        try:
            # 模拟检索日本雅虎财经或类似资讯站 (演示路径)
            search_url = f"https://www.bing.com/search?q={keyword}+株式+解説&setlang=ja"
            resp = requests.get(search_url, headers=self.headers, timeout=15)
            soup = BeautifulSoup(resp.text, 'html.parser')
            
            # 提取搜索结果中的描述性文字作为内容素材
            snippets = [s.get_text() for s in soup.find_all('p') if len(s.get_text()) > 40]
            return snippets
        except Exception as e:
            print(f"❌ 抓取失败: {e}")
            return []

    def build(self, keywords, output_file="white_template.html"):
        main_title = f"{keywords[0]}を中心とした日本市場の動向と投資家保護の重要性"
        body_html = ""

        for kw in keywords:
            snippets = self.fetch_jp_content(kw)
            if snippets:
                # 随机组合 3 段内容，确保存储内容的唯一性
                selected = random.sample(snippets, min(len(snippets), 3))
                section = f"<h2>{kw}に関する市場分析</h2>"
                section += "".join([f"<p>{s}</p>" for s in selected])
                body_html += section
                time.sleep(random.uniform(1, 3)) # 避免触发目标站频率限制

        final_html = self.template.format(title=main_title, content=body_html)
        
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(final_html)
        print(f"✅ 日文合规白页生成成功: {os.path.abspath(output_file)}")

if __name__ == "__main__":
    # 针对日本股票市场的核心关键词
    jp_keywords = ["新NISA", "東証プライム", "株主優待", "配当利回り", "日経平均"]
    JapanStockWhiteGen().build(jp_keywords)