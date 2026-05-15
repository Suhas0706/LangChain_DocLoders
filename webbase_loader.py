from langchain_community.document_loaders import WebBaseLoader

url = "https://www.amazon.in/gp/aw/d/B0FWD7G1K9/?_encoding=UTF8&pd_rd_plhdr=t&aaxitk=9f93078df2086b490323074b5503d4a0&hsa_cr_id=0&qid=1778825770&sr=1-1-e0fa1fdd-d857-4087-adda-5bd576b25987&aref=3hOdDxEYgZ&ref_=sbx_be_s_sparkle_dlcd_asin_0_img&pd_rd_w=HxOVw&content-id=amzn1.sym.9269eab1-ae85-443b-9ec2-b2fa4ebaad05%3Aamzn1.sym.9269eab1-ae85-443b-9ec2-b2fa4ebaad05&pf_rd_p=9269eab1-ae85-443b-9ec2-b2fa4ebaad05&pf_rd_r=FM49PY7Z48VN3BMFFK01&pd_rd_wg=l7XtP&pd_rd_r=686386df-c572-46db-885b-cbcdf5980f36"

loader = WebBaseLoader(url)

documents = loader.load()

print(documents)