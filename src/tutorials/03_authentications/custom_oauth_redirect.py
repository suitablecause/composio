from fastapi import FastAPI
from fastapi.responses import RedirectResponse
import uvicorn

from src.client import get_client

# Create a FastAPI app
app = FastAPI()

# Create a Composio client
composio = get_client()

@app.get("/authorize/")
def authorize_app():
    print("Authorizing app...")

    # retrieve the user id from your app
    user_id = "pg-test-6dadae77-9ae1-40ca-8e2e-ba2d1ad9ebc4"

    # retrieve the auth config id from your app
    auth_config_id = ""

    # initiate the connection request
    connection_request = composio.connected_accounts.initiate(
        user_id=user_id,
        auth_config_id=auth_config_id,
    )

    print(f"Redirecting to {connection_request.redirect_url}")
    return RedirectResponse(url=connection_request.redirect_url)

if __name__ == "__main__":
    # Run the FastAPI app on port 8000
    uvicorn.run("src.tutorials.03_authentications.custom_oauth_redirect:app", host="0.0.0.0", port=8000, reload=True)
