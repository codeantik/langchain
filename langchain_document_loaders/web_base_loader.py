from langchain_community.document_loaders import WebBaseLoader

url = "https://www.flipkart.com/apple-macbook-air-m4-16-gb-256-gb-ssd-macos-sequoia-mw0y3hn-a/p/itmad81d112ad068?pid=COMH9ZWQXZHDDRGZ&lid=LSTCOMH9ZWQXZHDDRGZAMRGTN&marketplace=FLIPKART&store=6bo%2Fb5g&srno=b_1_6&otracker=browse&fm=organic&iid=97d8b7cb-66cd-4fc5-9b7f-e266d701c3de.COMH9ZWQXZHDDRGZ.SEARCH&ppt=None&ppn=None&ssid=nuxspzkie80000001774252660109&ov_redirect=true"

loader = WebBaseLoader(
    web_path=url
)

docs = loader.load()

print(len(docs))

print(docs)