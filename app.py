
from flask import Flask, render_template

app = Flask(__name__)

videos = [
    {
        "id": 1,
        "title": "Beautiful Nature",
        "channel": "Nature World",
        "thumbnail": "https://images.unsplash.com/photo-1470770841072-f978cf4d019e?w=500",
        "url": "https://interactive-examples.mdn.mozilla.net/media/cc0-videos/flower.mp4",
        "type": "local"
    },
    {
        "id": 2,
        "title": "Amazing Mountains",
        "channel": "Travel Channel",
        "thumbnail": "https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?w=500",
        "url": "https://interactive-examples.mdn.mozilla.net/media/cc0-videos/flower.mp4",
        "type": "local"
    },
    {
        "id": 3,
        "title": "Beautiful Ocean",
        "channel": "Ocean Life",
        "thumbnail": "https://images.unsplash.com/photo-1507525428034-b723cf961d3e?w=500",
        "url": "https://interactive-examples.mdn.mozilla.net/media/cc0-videos/flower.mp4",
        "type": "local"
    },
    {
        "id": 4,
        "title": "Python Tutorial",
        "channel": "Programming Channel",
        "thumbnail": "https://img.youtube.com/vi/M7lc1UVf-VE/hqdefault.jpg",
        "url": "https://www.youtube.com/embed/M7lc1UVf-VE" ,
        "type": "youtube"
    },
    {
        "id": 5,
        "title": "Darlingey",
        "channel": "Sai Channel",
        "thumbnail": "https://placehold.co/500x280?text=Darlingey",
        "url": "/static/videos/Darlingey.mp4",
        "type": "local"
    }
]
@app.route("/")
def home():
    return render_template("index.html", videos=videos)

@app.route("/watch/<int:video_id>")
def watch(video_id):
    video = next((v for v in videos if v["id"] == video_id), None)

    if video is None:
        return "Video not found", 404

    return render_template("watch.html", video=video)

if __name__ == "__main__":
    app.run(debug=True)
