# Import dependencies
import Counter
import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer

class Processor:
    """
    A simplified class to process text data and add new feature columns.
    """

    def __init__(self, dataframe, weapons_file_path='data/weapons_list.txt'):
        self.df = dataframe.copy()
        self.weapons_list = self._load_weapons(weapons_file_path)

        # Ensure VADER lexicon is downloaded once
        try:
            nltk.data.find('sentiment/vader_lexicon.zip')
        except nltk.downloader.DownloadError:
            nltk.download('vader_lexicon')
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
        Performs all required text processing operations in a single method.
        """
        # 1. Add rarest_word column
        all_words = ' '.join(self.df['original_text'].dropna()).lower().split()
        word_counts = Counter(all_words)
        rarest_words = {word for word, count in word_counts.items() if count == min(word_counts.values())} if word_counts else set()
        self.df['rarest_word'] = self.df['original_text'].apply(lambda text: next((word for word in str(text).lower().split() if word in rarest_words), ''))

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


