from typing import Optional, Sequence
from xml.etree import ElementTree

import numpy as np

OME_TYPES = {
    np.bool_().dtype: "bool",
    np.int8().dtype: "int8",
    np.int16().dtype: "int16",
    np.int32().dtype: "int32",
    np.uint8().dtype: "uint8",
    np.uint16().dtype: "uint16",
    np.uint32().dtype: "uint32",
    np.float32().dtype: "float",
    np.float64().dtype: "double",
}


# The "interleaved" argument was added in version 0.7.2. To not introduce breaking
# changes, it is a keyword-only argument and can as such be handled by ome_xml_kwargs
# in third-party get_ome_xml implementations that do not (yet) support this argument
# (e.g., imctools).
def get_ome_xml(
    img: np.ndarray,
    image_name: Optional[str],
    channel_names: Optional[Sequence[str]],
    big_endian: bool,
    pixel_size: Optional[float],
    pixel_depth: Optional[float],
    *,
    interleaved: bool = False,
    **ome_xml_kwargs,
) -> ElementTree.ElementTree:
    pass
