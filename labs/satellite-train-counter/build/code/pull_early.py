import json, numpy as np, rasterio, urllib.request, sys
from rasterio.warp import transform_bounds
from rasterio.windows import from_bounds
from rasterio.enums import Resampling
import pystac_client, planetary_computer
LON,LAT,HALF=-105.348,50.378,1.6   # km half-width
T0,T1="2025-11-28","2026-05-27"
dlon=HALF/(111.32*np.cos(np.radians(LAT))); dlat=HALF/110.57
BB=(LON-dlon,LAT-dlat,LON+dlon,LAT+dlat)
N=int(2*HALF*100)  # 10 m grid
def read(href,res=N):
    with rasterio.open(href) as src:
        bb=transform_bounds("EPSG:4326",src.crs,*BB)
        return src.read(1,window=from_bounds(*bb,src.transform),out_shape=(res,res),resampling=Resampling.nearest,boundless=True,fill_value=0).astype(np.float32)
out={}
# Sentinel-2
body={"collections":["sentinel-2-l2a"],"bbox":list(BB),"datetime":f"{T0}T00:00:00Z/{T1}T23:59:59Z","limit":200,"query":{"eo:cloud_cover":{"lt":60}}}
req=urllib.request.Request("https://earth-search.aws.element84.com/v1/search",json.dumps(body).encode(),{"Content-Type":"application/json"})
feats=json.load(urllib.request.urlopen(req))["features"]
for it in sorted(feats,key=lambda x:x["properties"]["datetime"]):
    d=it["properties"]["datetime"][:16]
    try:
        scl=read(it["assets"]["scl"]["href"])
        bad=np.isin(scl,[0,3,8,9,10]).mean()   # nodata, shadow, cloud med/high, cirrus
        if bad>0.05: print("S2",d,"cloudy",round(bad,2)); continue
        arr=np.stack([read(it["assets"][b]["href"]) for b in ["red","green","blue","nir"]])
        out["S2_"+d]=arr; print("S2",d,"ok")
    except Exception as e: print("S2",d,"err",e)
# Sentinel-1 RTC
cat=pystac_client.Client.open("https://planetarycomputer.microsoft.com/api/stac/v1",modifier=planetary_computer.sign_inplace)
for it in sorted(cat.search(collections=["sentinel-1-rtc"],bbox=BB,datetime=f"{T0}/{T1}").items(),key=lambda x:x.datetime):
    d=it.datetime.strftime("%Y-%m-%dT%H:%M")
    try:
        vv=read(it.assets["vv"].href)
        if (vv==0).mean()>0.2: print("S1",d,"partial"); continue
        out["S1_"+d]=vv[None]; print("S1",d,"ok",it.properties.get("sat:orbit_state"))
    except Exception as e: print("S1",d,"err",str(e)[:100])
np.savez_compressed("pasqua_stack_early.npz",**out); print(len(out),"layers")
