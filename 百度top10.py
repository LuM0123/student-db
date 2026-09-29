#爬取百度热搜top 10并使用开发的方法类，存入数据库
import datetime
from bs4 import BeautifulSoup
import requests

from mysqlhelper import MySqlHelper
web_helper = MySqlHelper(host='127.0.0.1', user='root', password='ConnieMin2000123!', database= 'web_crawler')

class crawler:
    def __init__(self, url_to_crawl, tag_name, class_name, web_helper):
        self.web_helper = web_helper
        self.url_to_crawl = url_to_crawl
        self.cur_time = datetime.datetime.now()
        url_get_source = requests.get(url_to_crawl).text
        self.url_parsed = BeautifulSoup(url_get_source, "html.parser")
        self.tag_name = tag_name
        self.class_name = class_name
        match_elmts = self.url_parsed.find_all(tag_name, attrs = {"class": self.class_name})
        self.match_elmts = match_elmts

    def get_result(self):
        for element in self.match_elmts:
            print(element.text)

    def save_to_db(self):
        for element in self.match_elmts[1:11]:
            hot_10 = element.get_text()
            datee = datetime.datetime.now()
            tag_a = element.find_parent("a")
            get_source = tag_a.get('href')
            self.web_helper.INSERT(
                "INSERT INTO top_table (Description, Date, Source) VALUES ('{}', '{}', '{}')".format(hot_10, datee, get_source))

    def run(self):
        self.get_result()
        self.save_to_db()


Baidu_trending = crawler("https://top.baidu.com/board?platform=pc&sa=pcindex_entry", "div", "name_2Px2N", web_helper)
Baidu_trending.run()



#web_helper.CREATE_TABLE("CREATE TABLE top_table (ID int PRIMARY KEY,"
                                       #"Description VARCHAR(60) NOT NULL,"
                                       #"Date DATETIME,"
                                       #"Source VARCHAR(500))")
#web_helper.UPDATE("ALTER TABLE top_table "
                  #"MODIFY ID int AUTO_INCREMENT")


#bd = requests.get("https://top.baidu.com/board?platform=pc&sa=pcindex_entry").text
#bd_parsed = BeautifulSoup(bd, "html.parser")
#match_elmts = bd_parsed.find_all("div", attrs={"class": "name_2Px2N"})
#from mysqlhelper import MySqlHelper
#web_helper = MySqlHelper(host='127.0.0.1', user='root', password='ConnieMin2000123!', database= 'web_crawler')
#for element in match_elmts[1:11]:
    #hot_10 = element.get_text()
    #datee = datetime.datetime.now()
    #tag_a = element.find_parent("a")
    #get_source = tag_a.get('href')
    #web_helper.INSERT("INSERT INTO top_table (Description, Date, Source) VALUES ('{}', '{}', '{}')".format(hot_10, datee, get_source))


