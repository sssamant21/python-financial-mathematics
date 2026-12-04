"""Supplemental local fixture reader: UTF-8 JSON object, at most 4096 bytes."""
import json

def decode(raw):
    if type(raw) is not bytes or len(raw)>4096:
        raise ValueError("bounded fixture bytes required")
    def unique(pairs):
        result={}
        for key,value in pairs:
            if key in result:
                raise ValueError("duplicate fixture field")
            result[key]=value
        return result
    result=json.loads(raw.decode("utf-8"),object_pairs_hook=unique)
    if type(result) is not dict:
        raise ValueError("fixture object required")
    return result
