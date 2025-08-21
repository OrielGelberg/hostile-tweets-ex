import pandas as pd
from processor import Processor


class manager:
    def __init__(self,db):
        self.first_df = db.DataFrame([db])
        self.second_df = None
        self.Processor1 = Processor(self.first_df)


    def processor_manager(self):

        self.second_df = self.Processor1.process_data()



    def get_processer_data(self):
        return self.second_df
