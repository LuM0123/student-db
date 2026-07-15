#爬取百度热搜top 10并使用开发的方法类，存入数据库


import datetime
from bs4 import BeautifulSoup
import requests
bd = requests.get("https://top.baidu.com/board?platform=pc&sa=pcindex_entry").text
bd_parsed = BeautifulSoup(bd, "html.parser")
top_10 = bd_parsed.find_all("div", attrs={"class": "name_2Px2N"})
from mysqlhelper import MySqlHelper
web_helper = MySqlHelper(host='127.0.0.1', user='root', password='ConnieMin2000123!', database= 'web_crawler')
for trending in top_10[1:11]:
    hot_10 = trending.get_text()
    datee = datetime.datetime.now()
    tag_a = trending.find_parent("a")
    get_source = tag_a.get('href')
    web_helper.INSERT("INSERT INTO top_table (Description, Date, Source) VALUES ('{}', '{}', '{}')".format(hot_10, datee, get_source))



#web_helper.CREATE_TABLE("CREATE TABLE top_table (ID int PRIMARY KEY,"
                                       #"Description VARCHAR(60) NOT NULL,"
                                       #"Date DATETIME,"
                                       #"Source VARCHAR(500))")
#web_helper.UPDATE("ALTER TABLE top_table "
                  #"MODIFY ID int AUTO_INCREMENT")





