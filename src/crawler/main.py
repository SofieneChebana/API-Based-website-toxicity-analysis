import Crawler
import atexit
from DBHandler import DBHandler

def preventClosing(crawl):#to disconnect properly from the database.
    for ele in crawl:  
        ele.disconnect()
    
    
def main():
    question = input("Start crawling : 1 | Reset Database : 0 (Reset the UrlCrawler database to start the crawl from the beginning.) \n")
    if question == "1":
        print("allo")
        crawlers = []
        crawl1 = Crawler.Crawler()
        crawlers.append(crawl1)
        atexit.register(preventClosing,crawlers)
        while(True):
            pass
        print("error :  ")
    else:
        dbh = DBHandler("../../dataset/bdd/UrlCrawler.db")
        dbh.connect()
        dbh.query("DROP TABLE IF EXISTS LIST_URL;")
        dbh.query("CREATE TABLE LIST_URL(URL TEXT NOT NULL, PROFONDEUR INTEGER, FROM_SAFE INTEGER );")
        dbh.query("INSERT OR IGNORE INTO LIST_URL(URL,PROFONDEUR,FROM_SAFE) VALUES ('https://www.unicaen.fr',0,1);")
        dbh.query("INSERT OR IGNORE INTO LIST_URL(URL,PROFONDEUR,FROM_SAFE) VALUES ('https://www.lequipe.fr',0,0);")


if __name__ == "__main__":
    main()