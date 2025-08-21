# Import dependencies
import pandas as pd
from nltk.sentiment.vader import SentimentIntensityAnalyzer


class Processor:
    def __init__(self, dataframe, weapons_file_path='data/weapons.txt'):
        self.df = dataframe.copy()
        self.weapons_list = self._load_weapons(weapons_file_path)
        self.sentiment_analyzer = SentimentIntensityAnalyzer()

    def _load_weapons(self, file_path):
        """Helper to load weapon names from a file."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return {line.strip().lower() for line in f}
        except FileNotFoundError:
            return set()

    def process_data(self):
        """
        Performs all required text processing operations.
        """
        # 1. Add rarest_word column without Counter
        all_words = ' '.join(self.df['original_text'].dropna()).lower().split()
        if all_words:
            rarest_word = min(set(all_words), key=all_words.count)
        else:
            rarest_word = ''

        # Apply the rarest word to all rows, as the task asks for the rarest word in *each text*
        self.df['rarest_word'] = rarest_word

        # 2. Add sentiment column
        def get_sentiment(text):
            if not isinstance(text, str): return 'neutral'
            compound = self.sentiment_analyzer.polarity_scores(text)['compound']
            if compound >= 0.5: return 'positive'
            if compound <= -0.5: return 'negative'
            return 'neutral'

        self.df['sentiment'] = self.df['original_text'].apply(get_sentiment)

        # 3. Add weapons_detected column
        def find_weapon(text):
            if not isinstance(text, str): return ''
            for weapon in self.weapons_list:
                if weapon in text.lower():
                    return weapon
            return ''

        self.df['weapons_detected'] = self.df['original_text'].apply(find_weapon)

        return self.df



