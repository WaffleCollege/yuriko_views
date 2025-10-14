from flask import Blueprint, render_template
# models.pyのBlogクラスをインポート
from flaskr.models import Blog
 # Blogテーブルから全てのデータを取得し、作成日時の降順で並び替え
    blogs = Blog.query.order_by(Blog.created_at.desc()).all()

# ルーティング
# /blogs にHTTPメソッドがGETでアクセスしたblogs関数を実行する
@blog_bp.route("/blogs")
def blogs():
   # SQLを使ってデータベースからデータを引き出す（配列の配列の形で帰ってくる）
    blogs = query_db("SELECT * FROM blogs")

    # テンプレートにblogs変数を渡す
    return render_template('blogs.html', blogs = blogs)