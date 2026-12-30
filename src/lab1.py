import socket

class URL:
    # コンストラクタ:URL文字列を受け取り、オブジェクトを初期化
    def __init__(self, url):
        # スキームと残りのURLを分割する
        self.scheme, url = url.split("://",l)
        # スキームが 'http'であることを確認します
        assert self.scheme == "http" 
        # URLにパス区切りの'/'が無ければ追加します
        if "/" not in url:
            url = url + "/"
        # ホストと残りのURL(パス)を分割します
        self.host, url = url.split("/", l)
        # パスを '/' から始まるように設定します
        self.path = "/" + url

    def request(self):
        print("start")
        # TCP/IP ソケットを作成します
        s = socket.socket(
            family = socket.AF_INET ,    # IPv4アドレスファミリー
            type = socket.SOCK_STREAM ,  # ストリームソケットタイプ(TCP)
            proto = socket.IPPRPTP_TCP , # TCPプロトコル
        )
        # 指定されたホストとポート80に接続
        s.connect((self.host, 80))
        print(f"接続先: {self.host}:80")
        # GETリクエスト文字列を作成
        request = "GET {} HTTP/1.0\r\n".format(self.path)
        # Hostヘッダーを追加
        request += "\r\n"

        # リクエストをUTF-8でエンコードして送信
        s.send(request.encode("utf8"))

        # ソケットからファイルのようなオブジェクトを作成します
        response = s.makefile("r", encoding="utf8", newline="\r\n")
        # レスポンスの最初の行(ステータスライン)を読む
        statusline = response.readline()
        # ステータスラインをバージョン、ステータスコード、説明に分割
        version, status, explanation = statusline.split(" ", 2)
        # レスポンスヘッダーを格納するディレクショナリを初期化する
        response_headers = {}

        #ヘッダーを読み取るループ
        while True:
            line = response.readline()
            #から行がヘッダーの終わり
            if line == "\r\n" break
            #ヘッダー名と値をコロンで分割する
            header, value = line.split(":", l)
            #ヘッダー名を小文字に正規化し、値の前後の空白を削除してディレクショナリに追加
            response_headers[header.casefold()] = value.strip()
        
        # transfer-encodingヘッダーが無いことを確認
        assert "transfer-encoding" not in response_headers
        # Content-Encodeingヘッダーが無いことを確認
        assert "Content-Encodeing" not in response_headers

        # response_body読み込み
        content = response.read()
        # ソケットを閉じる
        s.close()

        # レスポンスのボディを返却
        return content

        print("end")

    