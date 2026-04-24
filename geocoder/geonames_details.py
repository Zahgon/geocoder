from __future__ import absolute_import

from geocoder.geonames import GeonamesQuery, GeonamesResult


class GeonamesFullResult(GeonamesResult):
    """ Get more information for given geonames_id, e.g timzone and administrative hierarchy"""

    @property
    def continent(self):
        pass

    @property
    def country_geonames_id(self):
        pass

    @property
    def state_geonames_id(self):
        pass

    @property
    def admin2(self):
        pass

    @property
    def admin2_geonames_id(self):
        pass

    @property
    def admin3(self):
        pass

    @property
    def admin3_geonames_id(self):
        pass

    @property
    def admin4(self):
        pass

    @property
    def admin4_geonames_id(self):
        pass

    @property
    def admin5(self):
        pass

    @property
    def admin5_geonames_id(self):
        pass

    @property
    def srtm3(self):
        pass

    @property
    def wikipedia(self):
        pass

    @property
    def timeZoneId(self):
        pass

    @property
    def timeZoneName(self):
        pass

    @property
    def rawOffset(self):
        pass

    @property
    def dstOffset(self):
        pass

    @property
    def bbox(self):
        pass


class GeonamesDetails(GeonamesQuery):
    """ Details:
        http://api.geonames.org/getJSON?geonameId=6094817&style=full
    """

    provider = 'geonames'
    method = 'details'

    _URL = 'http://api.geonames.org/getJSON'
    _RESULT_CLASS = GeonamesFullResult

    def _build_params(self, location, provider_key, **kwargs):
        """Will be overridden according to the targetted web service"""
        pass

    def _adapt_results(self, json_response):
        # the returned JSON contains the object.
        # Need to wrap it into an array
        pass


if __name__ == '__main__':
    c = GeonamesDetails(6094817)
    c.debug()
