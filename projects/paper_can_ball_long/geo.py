"""Coarse continent outlines (lat, lon in degrees) for the map beat. Hand-traced to ~1-2 degrees; their spherical
areas are checked against the published areas in FACT-CHECK.md (Africa 30.37M km^2, Greenland 2.166M km^2)."""
import numpy as np

AFRICA=[(35.8,-5.9),(37.0,10.0),(33.5,11.0),(32.5,15.0),(30.5,19.5),(32.8,22.5),(31.5,25.0),(31.3,32.0),(29.9,32.6),
        (22.0,36.8),(15.5,39.5),(12.5,43.3),(11.8,51.2),(2.0,45.3),(-4.0,39.7),(-10.5,40.5),(-15.0,40.7),(-19.8,34.9),
        (-25.9,32.9),(-29.9,31.0),(-34.0,25.6),(-34.8,20.0),(-34.0,18.4),(-29.0,16.6),(-22.9,14.5),(-17.3,11.8),
        (-12.5,13.5),(-8.8,13.2),(-5.9,12.3),(-1.0,9.0),(4.0,9.5),(4.3,6.0),(6.4,3.4),(5.6,-0.2),(4.4,-7.5),(6.3,-10.8),
        (9.5,-13.7),(14.7,-17.5),(20.8,-17.1),(27.0,-13.4),(30.4,-9.6),(33.6,-7.6)]
GREENLAND=[(83.2,-33.0),(82.0,-21.0),(79.0,-19.0),(75.0,-20.0),(70.5,-22.5),(68.0,-30.0),(65.6,-38.0),(62.0,-42.5),
           (59.8,-43.9),(61.0,-48.0),(64.2,-51.5),(66.9,-53.5),(69.2,-51.0),(70.7,-54.0),(72.8,-55.8),(76.3,-67.5),
           (78.0,-71.5),(79.8,-66.0),(81.3,-61.0),(82.2,-46.0)]
MADAGASCAR=[(-12.0,49.3),(-15.5,50.2),(-20.0,48.9),(-25.0,47.1),(-25.6,45.2),(-22.0,43.3),(-16.0,44.4),(-13.5,48.0)]


def sph_area_km2(poly,R=6371.0):
    """Spherical polygon area via the lat/lon trapezoid (Lambert) formula on densified edges."""
    pts=[]
    for (a,b),(c,d) in zip(poly,poly[1:]+poly[:1]):
        for t in np.linspace(0,1,20,endpoint=False): pts.append((a+(c-a)*t,b+(d-b)*t))
    lat=np.radians([p[0] for p in pts]); lon=np.radians([p[1] for p in pts])
    s=0.
    for i in range(len(pts)):
        j=(i+1)%len(pts)
        dl=lon[j]-lon[i]
        s+=dl*(2+np.sin(lat[i])+np.sin(lat[j]))
    return abs(s)*R*R/2


if __name__=='__main__':
    a=sph_area_km2(AFRICA)+sph_area_km2(MADAGASCAR); g=sph_area_km2(GREENLAND)
    print(f'Africa {a/1e6:.2f}M km2  Greenland {g/1e6:.2f}M km2  ratio {a/g:.1f}')
