import scrapy
from urllib.parse import urljoin, urlparse


class SiteSpider(scrapy.Spider):
    name = "site_spider"
    allowed_domains = ["primocys.com"]
    start_urls = ["https://primocys.com/"]

    custom_settings = {
        "DEPTH_LIMIT": 2
    }

    def clean_text(self, text):
        if not text:
            return None
        text = " ".join(text.split())
        return text if len(text) > 3 else None

    def parse(self, response):
        self.logger.info(f"Scraping: {response.url}")

        headings = {}
        for level in ["h1", "h2", "h3"]:
            values = []
            for h in response.css(f"{level}::text").getall():
                cleaned = self.clean_text(h)
                if cleaned:
                    values.append(cleaned)
            headings[level] = list(set(values))

        paragraphs = []
        for p in response.css("p"):
            text = self.clean_text(" ".join(p.css("::text").getall()))
            if text:
                paragraphs.append(text)

        links = set()
        for a in response.css("a::attr(href)").getall():
            full = urljoin(response.url, a)
            parsed = urlparse(full)

            if parsed.scheme.startswith("http") and parsed.netloc.endswith("primocys.com"):
                links.add(full)

        images = set()
        for img in response.css("img::attr(src)").getall():
            images.add(urljoin(response.url, img))

        yield {
            "page_url": response.url,
            "status": response.status,
            "title": self.clean_text(response.css("title::text").get()),
            "headings": headings,
            "paragraphs": paragraphs,
            "links": sorted(links),
            "images": sorted(images),
        }

        for link in links:
            yield scrapy.Request(
                url=link,
                callback=self.parse,
                dont_filter=True,
                meta={"handle_httpstatus_all": True}
            )
