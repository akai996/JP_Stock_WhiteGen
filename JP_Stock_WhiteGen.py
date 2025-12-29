import requests
from bs4 import BeautifulSoup
import datetime

def generate_white_content():
    print("🚀 正在从日经新闻/雅虎财经采集最新资讯...")
    
    # 采集目标：日经新闻 市场板块 (或使用 RSS 链接)
    target_url = "https://www.nikkei.com/news/category/market/"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }

    try:
        response = requests.get(target_url, headers=headers, timeout=10)
        response.encoding = 'utf-8'
        soup = BeautifulSoup(response.text, 'html.parser')

        # 提取新闻条目
        articles = []
        # 日经新闻通常使用特定的类名包裹文章标题，此处根据实际DOM进行提取
        for item in soup.select('article')[:12]: # 抓取前12条以确保页面长度
            title = item.find('span', class_=lambda x: x and 'title' in x)
            summary = item.find('p')
            if title:
                articles.append({
                    "title": title.get_text().strip(),
                    "summary": summary.get_text().strip() if summary else "最新の市場動向に関する詳細な分析レポートです。"
                })

        # 构建符合 V5 要求的白页模板
        html_content = f"""<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="UTF-8">
    <title>経済・マーケット最新情報 - 投資ニュースポータル</title>
    <style>
        body {{ font-family: 'Noto Sans JP', sans-serif; color: #333; line-height: 1.8; margin: 0; background: #f9f9f9; }}
        .header {{ background: #003366; color: #fff; padding: 20px; text-align: center; font-size: 24px; font-weight: bold; }}
        .container {{ max-width: 800px; margin: 20px auto; background: #fff; padding: 40px; box-shadow: 0 0 10px rgba(0,0,0,0.05); }}
        .article {{ margin-bottom: 40px; border-bottom: 1px solid #eee; padding-bottom: 20px; }}
        .title {{ font-size: 20px; color: #003366; font-weight: bold; margin-bottom: 10px; }}
        .meta {{ font-size: 12px; color: #999; margin-bottom: 15px; }}
        .summary {{ font-size: 15px; text-align: justify; }}
        .footer {{ text-align: center; padding: 40px; color: #999; font-size: 12px; border-top: 1px solid #eee; }}
    </style>
</head>
<body>
    <div class="header">マーケット・インサイト</div>
    <div class="container">
        <div class="meta">更新日: {datetime.date.today()} | 専門家による最新市場分析</div>
        """

        for art in articles:
            html_content += f"""
        <div class="article">
            <div class="title">{art['title']}</div>
            <p class="summary">{art['summary']}</p>
        </div>"""

        html_content += """
        <div class="footer">
            &copy; 2025 Market Insight Japan. All Rights Reserved.<br>
            利用規約 | プライバシーポリシー | 特定商取引法に基づく表記
        </div>
    </div>
</body>
</html>"""

        with open("white_template.html", "w", encoding="utf-8") as f:
            f.write(html_content)
        
        print(f"✅ 成功！已生成长篇幅资讯外壳，共 {len(articles)} 条新闻。")
        print("💡 该页面现在具备足够的物理高度，完美支持 V5 脚本的 500px 滚动触发。")

    except Exception as e:
        print(f"❌ 采集失败: {e}")

if __name__ == "__main__":
    generate_white_content()
