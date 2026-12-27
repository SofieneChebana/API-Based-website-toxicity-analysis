from reseau import Reseau
from webcontents import ParseContent
from Evaluation import Evaluation
import API


if __name__ == "__main__":
    
        print("Computing features for each url...")
        rx = Reseau.Reseau()
        pc = ParseContent.ParseContent()
        api = API.APIAnalyzer()
    
        eval = Evaluation(pc,api,rx)
        #eval.reset_ALL_URL()
        
        data = eval.evaluate_all_url()