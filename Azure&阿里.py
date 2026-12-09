from bs4 import BeautifulSoup
import requests
import json
import datetime

headers = {"User-Agent" : 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36'
}

from mysqlhelper import MySqlHelper
web_helper = MySqlHelper(host='127.0.0.1', user='root', password='11111', database= 'web_crawler')

class crawler:
    def __init__(self, url_to_crawl, tag_name, class_name, web_helper):
        self.web_helper = web_helper
        self.url_to_crawl = url_to_crawl
        html_content = requests.get(url_to_crawl, headers=headers).text
        self.html_parsed = BeautifulSoup(html_content, "html.parser")
        self.tag_name = tag_name
        self.class_name = class_name
        matched_elmts = self.html_parsed.find_all(tag_name, attrs={"class": self.class_name})
        self.matched_elmts = matched_elmts


#Alibaba cloud OSS
oss_url = "https://www.alibabacloud.com/en/product/oss/pricing?_p_lc=1&spm=a3c0i.15008052.8239932550..73f361e8bJJXhY"
#get_oss_html = requests.get(oss_url, headers=headers).text
#print(get_oss_html)
oss_region = crawler(oss_url, "div", "region-table Virginia", web_helper)
#print(oss_region.matched_elmts)
oss_table = oss_region.matched_elmts[0]
#print(oss_table)
oss_rows = oss_table.find_all("tr")
#print(oss_rows)
oss_header_row = oss_rows[0]
#print(oss_header_row)
oss_headers = oss_header_row.find_all("td")
#print(oss_headers)
for index, header in enumerate(oss_headers):
    #print(index, header.get_text())
    if header.get_text() == "Unit Price for Pay-as-you-go (/GB/Month)":
        oss_target_index = index
        #print(oss_target_index)
for element in oss_rows:
    oss_row_text = element.get_text()
    #print(oss_row_text)
    if "Standard Storage(LRS)" in oss_row_text and ">5GB" in oss_row_text:
        #print(oss_row_text)
        #print(element)
        oss_cells = element.find_all(["td", "th"])
        #print(oss_cells)
        oss_price_text = oss_cells[oss_target_index].get_text().replace("USD", "")
        #print(oss_price_text)
        oss_price_float = float(oss_price_text)
        #print(oss_price_float)
        oss_crawl_time = datetime.datetime.now()
        #print(oss_crawl_time)

#Azure Blob Storage
azure_blob_url = "https://azure.microsoft.com/en-au/pricing/details/storage/blobs/#pricing"
#get_azure_blob_html = requests.get(azure_blob_url, headers=headers).text
#print(get_azure_blob_html)
azure_blob_region = crawler(azure_blob_url, "div", "storage-table lrs flat", web_helper)
#print(azure_blob_region.matched_elmts[0])
#print(len(azure_blob_region.matched_elmts))
azure_blob_table = azure_blob_region.matched_elmts[0]
#print(len(azure_blob_table))
azure_blob_rows = azure_blob_table.find_all("tr")
#print(azure_blob_rows)
azure_blob_header_row = azure_blob_rows[0]
#print(azure_blob_header_row)
azure_blob_headers = azure_blob_header_row.find_all("th")
#print(azure_blob_headers)
for index, header in enumerate(azure_blob_headers):
    #print(index, header.get_text())
    if header.get_text() == "Hot":
        azure_blob_target_index = index
        #print(azure_blob_target_index)
for element in azure_blob_rows:
     azure_blob_row_text = element.get_text()
     if "First 50 terabyte (TB)/month" in azure_blob_row_text:
         #print(azure_blob_row_text)
         #print(element)
         azure_blob_cells = element.find_all(["td", "th"])
         azure_blob_price_cell = azure_blob_cells[azure_blob_target_index]
         #print(azure_blob_price_cell)
         azure_blob_price_span = azure_blob_price_cell.find("span")
         #print(azure_blob_price_span)
         azure_price_data = azure_blob_price_span["data-amount"]
         #print(azure_price_data)
         azure_price_dict = json.loads(azure_price_data)
         #print(azure_price_dict)
         azure_region_price = azure_price_dict["regional"]
         #print(azure_region_price)
         azure_EUS_price = azure_region_price["us-east"]
         #print(azure_EUS_price)
         azure_blob_crawl_time = datetime.datetime.now()
         #print(azure_blob_crawl_time)

price_difference = azure_EUS_price - oss_price_float
#print(round(price_difference, 4))

#Alibaba Cloud Data Transfer
cdt_url = "https://www.alibabacloud.com/help/en/cdt/internet-data-transfers/?spm=a2c63.p38356.help-menu-328555.d_1_1.6acb7aaf93nVZt"
get_cdt_html = requests.get(cdt_url, headers=headers).text
cdt_html_parsed = BeautifulSoup(get_cdt_html, "html.parser")
cdt_table = cdt_html_parsed.find("table", attrs={"id": "f650ee2041wd1"})
cdt_rows = cdt_table.find_all("tr")
#print(cdt_rows)
cdt_header_row = cdt_rows[0]
#print(cdt_header_row)
cdt_headers = cdt_header_row.find_all("td")
#print(cdt_headers)
for index, header in enumerate(cdt_headers):
    #print(index, header.get_text())
    if header.get_text() == "CDT 0 to 10 TB":
        cdt_target_index = index

for element in cdt_rows:
    cdt_row_text = element.get_text()
    if "US (Virginia)" in cdt_row_text:
        #print(cdt_row_text)
        cdt_price_text = element.find_all("td")[cdt_target_index].get_text()
        #print(cdt_price_text)
        cdtus_price_float = float(cdt_price_text)
        #print(cdtus_price_float)
        cdt_crawl_time = datetime.datetime.now()
        #print(cdt_crawl_time)

#Azure Bandwidth
bdw_url = "https://azure.microsoft.com/en-us/pricing/details/bandwidth/#pricing"
get_bdw_html = requests.get(bdw_url, headers=headers).text
bdw_html_parsed = BeautifulSoup(get_bdw_html, "html.parser")
bdw_section = bdw_html_parsed.find("section", attrs={"aria-label": "Internet Egress (routed via Microsoft Premium Global Network)"})
bdw_table = bdw_section.find("table")
#print(bdw_table)
bdw_rows = bdw_table.find_all("tr")
bdw_header_row = bdw_rows[0]
bdw_headers = bdw_header_row.find_all("th")
for index, header in enumerate(bdw_headers):
    if header.get_text() == "Next 10 TB/Month":
        bdw_target_index = index
        #print(bdw_target_index)

for element in bdw_rows:
    bdw_row_text = element.get_text()
    if "From North America, Europe to any destination" in bdw_row_text:
        bdw_price_text = element.find_all(["td", "th"])[bdw_target_index].get_text().replace("$","").replace("per GB", "")
        #print(bdw_price_text)
        bdw_price_float = float(bdw_price_text)
        #print(bdw_price_float)
        bdw_crawl_time = datetime.datetime.now()
        #print(bdw_crawl_time)

Price_difference = round(bdw_price_float - cdtus_price_float, 4)
#print(Price_difference)

#Cloud Pricing
#web_helper.CREATE_TABLE("CREATE TABLE Cloud_pricing (ID int PRIMARY KEY AUTO_INCREMENT,"
                                       #"Provider VARCHAR(45) NOT NULL,"
                                       #"Service VARCHAR(45),"
                                       #"Region VARCHAR(45),"
                                       #"Price_tier VARCHAR(45),"
                                       #"Price DECIMAL(6,4),"
                                       #"Unit VARCHAR(45),"
                                       #"Crawl_time DATETIME)")

#web_helper.UPDATE("ALTER TABLE Cloud_pricing "
                  #"ADD COLUMN Product VARCHAR(45)"
                  #"MODIFY COLUMN Product VARCHAR(45) AFTER Service"
                  #"UPDATE Cloud_pricing SET Product = '{}' WHERE Provider = 'Alibaba Cloud' AND Service = 'Object Storage' ".format('Object Storage Service(OSS)'
                  #"UPDATE Cloud_pricing SET Product = '{}' WHERE Provider = 'Azure' AND Service = 'Object Storage' ".format('Azure Blob Storage')
                  #"UPDATE Cloud_pricing SET Product = '{}' WHERE Provider = 'Alibaba Cloud' AND Service = 'Data Transfer' ".format('Cloud Data Transfer(CDT)')
                  #"UPDATE Cloud_pricing SET Product = '{}' WHERE Provider = 'Azure' AND Service = 'Data Transfer' ".format('Bandwidth'))



#price insert
#web_helper.INSERT("INSERT INTO Cloud_pricing (Provider, Service, Product, Region, Price_tier, Price, Unit, Crawl_time) VALUES ('{}', '{}', '{}', '{}', '{}', {}, '{}', '{}')". format('Alibaba Cloud', 'Object Storage', 'Object Storage Service(OSS)', 'US(Virginia)', 'Standard storage (LRS), >5GB', oss_price_float, 'USD/GB/Month', oss_crawl_time))

#web_helper.INSERT("INSERT INTO Cloud_pricing (Provider, Service, Product, Region, Price_tier, Price, Unit, Crawl_time) VALUES ('{}', '{}', '{}', '{}', '{}', {}, '{}', '{}')". format('Azure', 'Object Storage', 'Azure Blob Storage', 'East US', 'HOT, First 50 TB/month', azure_EUS_price, 'USD/GB/Month', azure_blob_crawl_time))

#web_helper.INSERT("INSERT INTO Cloud_pricing (Provider, Service, Product, Region, Price_tier, Price, Unit, Crawl_time) VALUES ('{}', '{}', '{}', '{}', '{}', {}, '{}', '{}')". format('Alibaba Cloud', 'Data Transfer', 'Cloud Data Transfer(CDT)', 'US(Virginia)', '0 to 10 TB', cdtus_price_float, 'USD/GB', cdt_crawl_time))

#web_helper.INSERT("INSERT INTO Cloud_pricing (Provider, Service, Product, Region, Price_tier, Price, Unit, Crawl_time) VALUES ('{}', '{}', '{}', '{}', '{}', {}, '{}', '{}')". format('Azure', 'Data Transfer', 'Bandwidth', 'North America, Europe', 'Next 10 TB/Month', bdw_price_float, 'USD/GB', bdw_crawl_time))

