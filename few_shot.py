import json
import pandas as pd


class FewShotPosts:
    def __init__(self, file_path="data/processed_posts.json"):
        self.df = None
        self.unique_tags = None
        self.load_posts(file_path)

    def load_posts(self, file_path):
        with open(file_path, encoding="utf-8") as f:
            posts = json.load(f)

        df = pd.json_normalize(posts)

        df["length"] = df["line_count"].apply(self.categorize_length)

        all_tags = df["tags"].sum()
        self.unique_tags = list(set(all_tags))

        self.df = df

    def categorize_length(self, line_count):
        if line_count < 25:
            return "Short"
        elif  25 <= line_count <= 35:
            return "Medium"
        else:
            return "Long"

    def get_tags(self):
        return self.unique_tags

    def get_filtered_posts(self, length, language, tag):
        df_filtered = self.df[
            (self.df['tags'].apply(lambda tags: tag in tags)) &
            (self.df['language'] == language) &
            (self.df['length'] == length)
            ]
        return df_filtered.to_dict(orient='records')

if __name__ == "__main__":
    fs = FewShotPosts()
    posts = fs.get_filtered_posts("Short", "English", "Motivation")
    print(posts)