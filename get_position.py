import requests
from exceptions import AllPlacesIteratedException
from dotenv import load_dotenv
import os

load_dotenv()


def find_position(page: int, cid: str, query: str) -> dict:
  url = os.getenv("URL_PLACES")
  payload = {
    "q": query,
    "gl": "by",
    "hl": "ru"
  }
  if page>1:
    payload["page"] = page

  headers = {
  'X-API-KEY': os.getenv("API_KEY"),
  'Content-Type': 'application/json'
  }

  response = requests.request("POST", url, headers=headers, json=payload)
  r_json = response.json()
  for p in r_json["places"]:
    if cid == p["cid"]:
      return {"position": p["position"]+(page-1)*10,
              "name": p["title"],
              "rating": p["rating"],
              "website": get_link_to_site(cid),
      }
    if len(r_json["places"])<10:
      raise AllPlacesIteratedException
  return None


def get_link_to_site(cid: str):
   url = os.getenv("URL_MAPS")
   payload = {
   "hl": "ru",
    "cid": cid
  }
   headers = {
    'X-API-KEY': os.getenv("API_KEY"),
    'Content-Type': 'application/json'
  }

   response = requests.request("POST", url, headers=headers, json=payload)
   r_json = response.json()
   return r_json["places"][0]["website"] if "website" in r_json["places"][0] else ""
