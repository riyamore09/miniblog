# ✅ CORRECTED Flask Blog Platform - Fixed NameError
from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient
from bson.objectid import ObjectId
from datetime import datetime

# ✅ Fix: Use double underscores __name__ (this was the issue!)
app = Flask(__name__)

# ✅ MongoDB Atlas connection string
try:
    client = MongoClient("mongodb+srv://moreganeshd_db_user:<db_password>@cluster0.kik53kd.mongodb.net/")
    db = client["riya"]  # Using the database name from your image
    posts = db["blog_posts"]  # Collection name for blog posts
    print("✅ MongoDB connection successful!")
except Exception as e:
    print(f"❌ MongoDB connection failed: {e}")

@app.route("/")
def index():
    """Display all blog posts on homepage"""
    try:
        all_posts = list(posts.find().sort("date", -1))  # Sort by newest first
        print(f"📄 Found {len(all_posts)} posts")
        return render_template("index.html", posts=all_posts)
    except Exception as e:
        print(f"❌ Error loading posts: {e}")
        return render_template("index.html", posts=[])

@app.route("/create", methods=["GET", "POST"])
def create():
    """Create a new blog post"""
    if request.method == "POST":
        try:
            # Get form data
            title = request.form.get("title", "").strip()
            content = request.form.get("content", "").strip()
            author = request.form.get("author", "").strip()
            
            # Validate form data
            if not title or not content or not author:
                print("❌ Missing required fields")
                return render_template("create.html")
            
            # Create date
            date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            # Insert new post into MongoDB
            result = posts.insert_one({
                "title": title, 
                "content": content, 
                "author": author, 
                "date": date
            })
            
            print(f"✅ New post created with ID: {result.inserted_id}")
            print(f"📝 Title: {title}")
            print(f"✍️ Author: {author}")
            
            return redirect(url_for("index"))
            
        except Exception as e:
            print(f"❌ Error creating post: {e}")
            return render_template("create.html")
    
    # GET request - show the form
    return render_template("create.html")

@app.route("/edit/<id>", methods=["GET", "POST"])
def edit(id):
    """Edit an existing blog post"""
    try:
        post = posts.find_one({"_id": ObjectId(id)})
        
        if not post:
            print(f"❌ Post not found with ID: {id}")
            return redirect(url_for("index"))
        
        if request.method == "POST":
            # Get form data
            title = request.form.get("title", "").strip()
            content = request.form.get("content", "").strip()
            author = request.form.get("author", "").strip()
            
            # Validate form data
            if not title or not content or not author:
                print("❌ Missing required fields for update")
                return render_template("edit.html", post=post)
            
            # Update the post
            posts.update_one(
                {"_id": ObjectId(id)}, 
                {"$set": {
                    "title": title,
                    "content": content,
                    "author": author
                }}
            )
            
            print(f"✅ Post updated successfully: {title}")
            return redirect(url_for("index"))
        
        # GET request - show the edit form
        return render_template("edit.html", post=post)
        
    except Exception as e:
        print(f"❌ Error in edit function: {e}")
        return redirect(url_for("index"))

@app.route("/delete/<id>")
def delete(id):
    """Delete a blog post"""
    try:
        result = posts.delete_one({"_id": ObjectId(id)})
        
        if result.deleted_count > 0:
            print(f"✅ Post deleted successfully: {id}")
        else:
            print(f"❌ Post not found for deletion: {id}")
            
    except Exception as e:
        print(f"❌ Error deleting post: {e}")
        
    return redirect(url_for("index"))

# ✅ CRITICAL FIX: Use proper __name__ and __main__ with double underscores
if __name__ == "__main__":
    print("🚀 Starting Flask Blog Platform...")
    print("📝 Database: riya")
    print("📂 Collection: blog_posts")
    print("🌐 Server will run on http://127.0.0.1:5000")
    
    # Test database connection
    try:
        client.admin.command('ping')
        print("✅ MongoDB Atlas connection verified!")
    except Exception as e:
        print(f"❌ MongoDB connection test failed: {e}")
    
    # Start the Flask application
    app.run(debug=True, host='127.0.0.1', port=5000)