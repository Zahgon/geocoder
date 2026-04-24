#!/usr/bin/python
# coding: utf8

import re
import geocoder
from six import string_types
try:
    from statistics import mean
except ImportError:
    def mean(args):
        pass


class Location(object):
    """ Location container """
    lat = None
    lng = None

    def __init__(self, location, **kwargs):
        self.location = location
        self.kwargs = kwargs
        self._check_input(location)

    @property
    def ok(self):
        pass

    @staticmethod
    def _convert_float(number):
        pass

    def _check_input(self, location):
        # Checking for a LatLng String
        pass

    def _check_for_list(self, location):
        # Standard LatLng list or tuple with 2 number values
        pass

    def _check_for_dict(self, location):
        # Standard LatLng list or tuple with 2 number values
        pass

    @property
    def latlng(self):
        pass

    @property
    def latitude(self):
        pass

    @property
    def longitude(self):
        pass

    @property
    def xy(self):
        pass

    def __str__(self):
        if self.ok:
            return u'{0}, {1}'.format(self.lat, self.lng)
        return u''


class BBox(object):
    """BBox container"""

    DEGREES_TOLERANCE = 0.5

    @classmethod
    def factory(cls, arg):
        # validate input first
        pass

    def __init__(self, bbox=None, bounds=None,
                 lat=None, lng=None,
                 west=None, south=None, east=None, north=None):
        if bounds is not None and bounds.get('southwest') and bounds.get('northeast'):
            self.south, self.west = map(float, bounds['southwest'])
            self.north, self.east = map(float, bounds['northeast'])
        elif bbox is not None and all(bbox):
            self.west, self.south, self.east, self.north = map(float, bbox)
        elif lat is not None and lng is not None:
            self.south = float(lat) - self.DEGREES_TOLERANCE
            self.north = float(lat) + self.DEGREES_TOLERANCE
            self.west = float(lng) - self.DEGREES_TOLERANCE
            self.east = float(lng) + self.DEGREES_TOLERANCE
        elif all([west, south, east, north]):
            self.west, self.south, self.east, self.north = map(
                float, [west, south, east, north])
        else:
            raise ValueError("Could not create BBox/Bounds from given arguments")

    @property
    def lat(self):
        pass

    @property
    def lng(self):
        pass

    @property
    def latlng(self):
        pass

    @property
    def latitude(self):
        pass

    @property
    def longitude(self):
        pass

    @property
    def xy(self):
        pass

    @property
    def as_dict(self):
        pass


if __name__ == '__main__':
    l = Location([0.0, 0.0])
    print(l.lng)
