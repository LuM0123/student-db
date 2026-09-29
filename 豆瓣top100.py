#爬取豆瓣电影top100并存数据库，根据可视化服务想要展示的图标来设计数据库字段
from bs4 import BeautifulSoup
import requests

headers = {"User-Agent" : "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.6.2 Safari/605.1.15"
}

from mysqlhelper import MySqlHelper
web_helper = MySqlHelper(host='127.0.0.1', user='root', password='ConnieMin2000123!', database= 'web_crawler')

class crawler:
    def __init__(self, url_to_crawl, tag_name, class_name, web_helper):
        self.web_helper = web_helper
        self.url_to_crawl = url_to_crawl
        url_get_source = requests.get(url_to_crawl, headers=headers).text
        self.url_parsed = BeautifulSoup(url_get_source, "html.parser")
        self.tag_name = tag_name
        self.class_name = class_name
        match_elmts = self.url_parsed.find_all(tag_name, attrs={"class": self.class_name})
        self.match_elmts = match_elmts

    def get_ranking(self):
        for element in self.match_elmts[:100]:
            get_name = element.find("span", {"class": "title"})
            get_rate = element.find("span", {"class": "rating_num"})
            mname = get_name.get_text()
            mrates = get_rate.get_text()
            class_p = element.find("p", {"class": False})
            classp_text = class_p.get_text()
            text_split = classp_text.split("/")
            if len(text_split) > 3:
                mtype = text_split[3].strip()
            else:
                mtype = None
            mcountry = text_split[2].strip()
            print(mname)
            print(mrates)
            #print(text_split)
            print(mtype)
            print(mcountry)

            self.web_helper.INSERT(
                "INSERT INTO top_100 (NAME, TYPE, COUNTRY, RATE) VALUES ('{}', '{}', '{}', '{}')".format(mname, mtype,
                                                                                                 mcountry, mrates))

    def run(self):
        self.get_ranking()

for page in range(0, 100, 25):
    url = f"https://movie.douban.com/top250?start={page}"
    print(f"crawling: {page}")

    Douban_trending = crawler(url, "div", "info", web_helper)
    Douban_trending.run()



#web_helper.CREATE_TABLE("CREATE TABLE top_100 (ID int PRIMARY KEY,"
                                       #"NAME VARCHAR(45) NOT NULL,"
                                       #"TYPE VARCHAR(45),"
                                       #"COUNTRY VARCHAR(45),"
                                       #"RATE float)")
#web_helper.UPDATE("ALTER TABLE top_100 "
                  #"MODIFY ID int AUTO_INCREMENT")
#web_helper.UPDATE("ALTER TABLE top_100 "
                  #"MODIFY COUNTRY VARCHAR(200)")
