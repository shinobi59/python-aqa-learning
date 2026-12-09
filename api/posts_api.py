from api.BaseAPI import BaseAPI



class PostsAPI(BaseAPI):
    def get_posts(self):
        return self._request("GET", "/posts")

    def get_post(self, post_id):
        return self._request("GET", f"/posts/{post_id}")

    def get_user_posts(self, user_id):
        return self._request("GET","/posts", params={"user_id": user_id})

    def create_post(self, payload):
        return self._request("POST", f"/users/posts", payload=payload)
