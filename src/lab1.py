class URL:
    # コンストラクタ:URL文字列を受け取り、オブジェクトを初期化
    def __init__(self, url):
        # スキームと残りのURLを分割する
        self.scheme, url = url.split("://",l)
        # スキームが 'http'であることを確認します
        assert self.scheme == "http" 