import urllib


class AsyncSpaces:
    def __init__(self, session):
        super().__init__()
        self._session = session

    def updateNetworkSpacesAuth(self, networkId: str, **kwargs):
        """
        **Set the Spaces token**
        https://developer.cisco.com/meraki/api-v1/#!update-network-spaces-auth

        - networkId (string): Network ID
        - token (object): The token from Spaces
        """

        kwargs.update(locals())

        metadata = {
            "tags": ["spaces", "configure", "auth"],
            "operation": "updateNetworkSpacesAuth",
        }
        networkId = urllib.parse.quote(str(networkId), safe="")
        resource = f"/networks/{networkId}/spaces/auth"

        body_params = [
            "token",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}

        if self._session._validate_kwargs:
            all_params = [] + body_params
            invalid = [k for k in kwargs if k.strip() not in all_params and k != "self"]
            if invalid and self._session._logger:
                self._session._logger.warning(f"updateNetworkSpacesAuth: ignoring unrecognized kwargs: {invalid}")

        return self._session.put(metadata, resource, payload)

    def createNetworkSpacesSitesBuilding(self, networkId: str, name: str, bounds: dict, **kwargs):
        """
        **Create a new building**
        https://developer.cisco.com/meraki/api-v1/#!create-network-spaces-sites-building

        - networkId (string): Network ID
        - name (string): The name of the building
        - bounds (object): Geographic bounding box for the building, expressed as north-east and south-west corner coordinates.
        """

        kwargs = locals()

        metadata = {
            "tags": ["spaces", "configure", "sites", "buildings"],
            "operation": "createNetworkSpacesSitesBuilding",
        }
        networkId = urllib.parse.quote(str(networkId), safe="")
        resource = f"/networks/{networkId}/spaces/sites/buildings"

        body_params = [
            "name",
            "bounds",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}

        if self._session._validate_kwargs:
            all_params = [] + body_params
            invalid = [k for k in kwargs if k.strip() not in all_params and k != "self"]
            if invalid and self._session._logger:
                self._session._logger.warning(f"createNetworkSpacesSitesBuilding: ignoring unrecognized kwargs: {invalid}")

        return self._session.post(metadata, resource, payload)

    def updateNetworkSpacesSitesBuilding(self, networkId: str, buildingId: str, **kwargs):
        """
        **Update a building**
        https://developer.cisco.com/meraki/api-v1/#!update-network-spaces-sites-building

        - networkId (string): Network ID
        - buildingId (string): Building ID
        - name (string): The name of the building
        - bounds (object): Geographic bounding box for the building, expressed as north-east and south-west corner coordinates.
        """

        kwargs.update(locals())

        metadata = {
            "tags": ["spaces", "configure", "sites", "buildings"],
            "operation": "updateNetworkSpacesSitesBuilding",
        }
        networkId = urllib.parse.quote(str(networkId), safe="")
        buildingId = urllib.parse.quote(str(buildingId), safe="")
        resource = f"/networks/{networkId}/spaces/sites/buildings/{buildingId}"

        body_params = [
            "name",
            "bounds",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}

        if self._session._validate_kwargs:
            all_params = [] + body_params
            invalid = [k for k in kwargs if k.strip() not in all_params and k != "self"]
            if invalid and self._session._logger:
                self._session._logger.warning(f"updateNetworkSpacesSitesBuilding: ignoring unrecognized kwargs: {invalid}")

        return self._session.put(metadata, resource, payload)

    def deleteNetworkSpacesSitesBuilding(self, networkId: str, buildingId: str):
        """
        **Delete a building and all floors assigned to it.**
        https://developer.cisco.com/meraki/api-v1/#!delete-network-spaces-sites-building

        - networkId (string): Network ID
        - buildingId (string): Building ID
        """

        metadata = {
            "tags": ["spaces", "configure", "sites", "buildings"],
            "operation": "deleteNetworkSpacesSitesBuilding",
        }
        networkId = urllib.parse.quote(str(networkId), safe="")
        buildingId = urllib.parse.quote(str(buildingId), safe="")
        resource = f"/networks/{networkId}/spaces/sites/buildings/{buildingId}"

        return self._session.delete(metadata, resource)

    def createNetworkSpacesSitesFloor(
        self, networkId: str, name: str, floorHeight: float, shortName: str, coordinates: dict, floorNumber: int, **kwargs
    ):
        """
        **Create a floor and upload its floor plan**
        https://developer.cisco.com/meraki/api-v1/#!create-network-spaces-sites-floor

        - networkId (string): Network ID
        - name (string): The name of your floor plan. Maximum 255 characters.
        - floorHeight (number): The height of the floor in meters.
        - shortName (string): The short name of the floor. Maximum 32 characters.
        - coordinates (object): The longitude and latitude of the corners and center of your floor plan. The 'coordinates.center' or two adjacent corners (e.g. 'coordinates.top.left' and 'coordinates.bottom.left') must be specified. If 'coordinates.center' is specified, the floor plan is placed over that point with no rotation. If two adjacent corners are specified, the floor plan is rotated to line up with the two specified points. The aspect ratio of the floor plan's image is preserved regardless of which corners/center are specified. (This means if that more than two corners are specified, only two corners may be used to preserve the floor plan's aspect ratio.). No two points can have the same latitude, longitude pair.
        - floorNumber (integer): The floor number within the building, as displayed in an elevator. Any integer no greater than 100.
        - building (object): The building that this floor belongs to. Optional; omit to leave the floor unassigned to a building. On update, a floor already assigned to a building cannot be moved to another building.
        - digitalMaps (object): Optional standard-map publication data. When present, source is required and identifies the generated image to store as the floor plan, and source plus calibration metadata are used to publish the standard map. Legacy image and image.url fields are accepted and ignored; they never determine the stored image.
        - image (object): The floor plan image to upload as base64-encoded contents. Required when 'digitalMaps' is omitted; omit when 'digitalMaps' is provided.
        """

        kwargs.update(locals())

        metadata = {
            "tags": ["spaces", "configure", "sites", "floors"],
            "operation": "createNetworkSpacesSitesFloor",
        }
        networkId = urllib.parse.quote(str(networkId), safe="")
        resource = f"/networks/{networkId}/spaces/sites/floors"

        body_params = [
            "name",
            "floorHeight",
            "shortName",
            "coordinates",
            "floorNumber",
            "building",
            "digitalMaps",
            "image",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}

        if self._session._validate_kwargs:
            all_params = [] + body_params
            invalid = [k for k in kwargs if k.strip() not in all_params and k != "self"]
            if invalid and self._session._logger:
                self._session._logger.warning(f"createNetworkSpacesSitesFloor: ignoring unrecognized kwargs: {invalid}")

        return self._session.post(metadata, resource, payload)

    def updateNetworkSpacesSitesFloor(self, networkId: str, floorId: str, **kwargs):
        """
        **Update a floor plan's geolocation and other meta data**
        https://developer.cisco.com/meraki/api-v1/#!update-network-spaces-sites-floor

        - networkId (string): Network ID
        - floorId (string): Floor ID
        - name (string): The name of your floor plan. Maximum 255 characters.
        - floorHeight (number): The height of the floor in meters.
        - shortName (string): The short name of the floor. Maximum 32 characters.
        - coordinates (object): The longitude and latitude of the corners and center of your floor plan. If you want to change the geolocation data of your floor plan, either the 'coordinates.center' or two adjacent corners (e.g. 'coordinates.top.left' and 'coordinates.bottom.left') must be specified. If 'coordinates.center' is specified, the floor plan is placed over that point with no rotation. If two adjacent corners are specified, the floor plan is rotated to line up with the two specified points. The aspect ratio of the floor plan's image is preserved regardless of which corners/center are specified. (This means if that more than two corners are specified, only two corners may be used to preserve the floor plan's aspect ratio.). No two points can have the same latitude, longitude pair. On update, 'coordinates' is applied as a whole and is not merged field-by-field with the existing placement: to reposition the floor plan, provide a complete new placement (either 'coordinates.center' or two adjacent corners); omit 'coordinates' entirely to keep the existing placement unchanged.
        - floorNumber (integer): The floor number within the building, as displayed in an elevator. Any integer no greater than 100.
        - building (object): The building that this floor belongs to. Optional; omit to leave the floor unassigned to a building. On update, a floor already assigned to a building cannot be moved to another building.
        - digitalMaps (object): Optional standard-map publication data. The center and target calibrations are required when this object is present, while source is optional. Supply source to replace the stored image with the corresponding generated Digital Maps image. Omit source to preserve the existing image and publish calibration-only changes. Legacy image and image.url fields are accepted and ignored; they never determine the stored image.
        - image (object): The new floor plan image to upload, provided as base64-encoded 'contents'. Omit to keep the existing image.
        """

        kwargs.update(locals())

        metadata = {
            "tags": ["spaces", "configure", "sites", "floors"],
            "operation": "updateNetworkSpacesSitesFloor",
        }
        networkId = urllib.parse.quote(str(networkId), safe="")
        floorId = urllib.parse.quote(str(floorId), safe="")
        resource = f"/networks/{networkId}/spaces/sites/floors/{floorId}"

        body_params = [
            "name",
            "floorHeight",
            "shortName",
            "coordinates",
            "floorNumber",
            "building",
            "digitalMaps",
            "image",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}

        if self._session._validate_kwargs:
            all_params = [] + body_params
            invalid = [k for k in kwargs if k.strip() not in all_params and k != "self"]
            if invalid and self._session._logger:
                self._session._logger.warning(f"updateNetworkSpacesSitesFloor: ignoring unrecognized kwargs: {invalid}")

        return self._session.put(metadata, resource, payload)

    def deleteNetworkSpacesSitesFloor(self, networkId: str, floorId: str):
        """
        **Delete a floor plan**
        https://developer.cisco.com/meraki/api-v1/#!delete-network-spaces-sites-floor

        - networkId (string): Network ID
        - floorId (string): Floor ID
        """

        metadata = {
            "tags": ["spaces", "configure", "sites", "floors"],
            "operation": "deleteNetworkSpacesSitesFloor",
        }
        networkId = urllib.parse.quote(str(networkId), safe="")
        floorId = urllib.parse.quote(str(floorId), safe="")
        resource = f"/networks/{networkId}/spaces/sites/floors/{floorId}"

        return self._session.delete(metadata, resource)

    def getOrganizationBuildingFloorMapConfiguration(self, organizationId: str, buildingId: str, floorId: str, **kwargs):
        """
        **Get the building center and available STD, IMAGE, and PRO map configurations for a floor in an accessible building**
        https://developer.cisco.com/meraki/api-v1/#!get-organization-building-floor-map-configuration

        - organizationId (string): Organization ID
        - buildingId (string): Building ID
        - floorId (string): Floor ID
        - networkIds (array): Optional single network ID to limit the request to an accessible network.
        """

        kwargs.update(locals())

        metadata = {
            "tags": ["spaces", "configure", "buildings", "floors", "config"],
            "operation": "getOrganizationBuildingFloorMapConfiguration",
        }
        organizationId = urllib.parse.quote(str(organizationId), safe="")
        buildingId = urllib.parse.quote(str(buildingId), safe="")
        floorId = urllib.parse.quote(str(floorId), safe="")
        resource = f"/organizations/{organizationId}/spaces/buildings/{buildingId}/floors/{floorId}/config"

        query_params = [
            "networkIds",
        ]
        params = {k.strip(): v for k, v in kwargs.items() if k.strip() in query_params}

        array_params = [
            "networkIds",
        ]
        for k, v in kwargs.items():
            if k.strip() in array_params:
                params[f"{k.strip()}[]"] = kwargs[f"{k}"]
                params.pop(k.strip())

        if self._session._validate_kwargs:
            all_params = query_params + array_params
            invalid = [k for k in kwargs if k.strip() not in all_params and k != "self"]
            if invalid and self._session._logger:
                self._session._logger.warning(
                    f"getOrganizationBuildingFloorMapConfiguration: ignoring unrecognized kwargs: {invalid}"
                )

        return self._session.get(metadata, resource, params)

    def getOrganizationBuildingFloorTile(
        self, zoom: int, x: int, y: int, organizationId: str, buildingId: str, floorId: str, **kwargs
    ):
        """
        **Download a vector map tile for a floor in a building**
        https://developer.cisco.com/meraki/api-v1/#!get-organization-building-floor-tile

        - zoom (integer): Tile zoom level (12 through 22).
        - x (integer): Tile column within the zoom grid.
        - y (integer): Tile row within the zoom grid.
        - organizationId (string): Organization ID
        - buildingId (string): Building ID
        - floorId (string): Floor ID
        - networkIds (array): Optional network IDs to limit the request to accessible networks.
        """

        kwargs.update(locals())

        metadata = {
            "tags": ["spaces", "configure", "buildings", "floors", "tiles", "{y}.pbf"],
            "operation": "getOrganizationBuildingFloorTile",
        }
        zoom = urllib.parse.quote(str(zoom), safe="")
        x = urllib.parse.quote(str(x), safe="")
        y = urllib.parse.quote(str(y), safe="")
        organizationId = urllib.parse.quote(str(organizationId), safe="")
        buildingId = urllib.parse.quote(str(buildingId), safe="")
        floorId = urllib.parse.quote(str(floorId), safe="")
        resource = f"/organizations/{organizationId}/spaces/buildings/{buildingId}/floors/{floorId}/tiles/{zoom}/{x}/{y}.pbf"

        query_params = [
            "networkIds",
        ]
        params = {k.strip(): v for k, v in kwargs.items() if k.strip() in query_params}

        array_params = [
            "networkIds",
        ]
        for k, v in kwargs.items():
            if k.strip() in array_params:
                params[f"{k.strip()}[]"] = kwargs[f"{k}"]
                params.pop(k.strip())

        if self._session._validate_kwargs:
            all_params = query_params + array_params
            invalid = [k for k in kwargs if k.strip() not in all_params and k != "self"]
            if invalid and self._session._logger:
                self._session._logger.warning(f"getOrganizationBuildingFloorTile: ignoring unrecognized kwargs: {invalid}")

        return self._session.get(metadata, resource, params)

    def getOrganizationSpacesIntegrateStatus(self, organizationId: str):
        """
        **Get the status of the Spaces integration in Meraki**
        https://developer.cisco.com/meraki/api-v1/#!get-organization-spaces-integrate-status

        - organizationId (string): Organization ID
        """

        metadata = {
            "tags": ["spaces", "configure", "integrate", "status"],
            "operation": "getOrganizationSpacesIntegrateStatus",
        }
        organizationId = urllib.parse.quote(str(organizationId), safe="")
        resource = f"/organizations/{organizationId}/spaces/integrate/status"

        return self._session.get(metadata, resource)

    def removeOrganizationSpacesIntegration(self, organizationId: str):
        """
        **Remove the Spaces integration from Meraki**
        https://developer.cisco.com/meraki/api-v1/#!remove-organization-spaces-integration

        - organizationId (string): Organization ID
        """

        metadata = {
            "tags": ["spaces", "configure", "integration"],
            "operation": "removeOrganizationSpacesIntegration",
        }
        organizationId = urllib.parse.quote(str(organizationId), safe="")
        resource = f"/organizations/{organizationId}/spaces/integration/remove"

        return self._session.post(metadata, resource)

    def getOrganizationMapFeatures(self, organizationId: str, networkIds: list, **kwargs):
        """
        **Get GeoJSON features for an accessible building floor or a source reference**
        https://developer.cisco.com/meraki/api-v1/#!get-organization-map-features

        - organizationId (string): Organization ID
        - networkIds (array): The single network ID to use for the feature lookup.
        - buildingId (string): Building ID. Supply with floorId, or use sourceReference instead.
        - floorId (string): Floor ID. Accepts the numeric ID or its g_ prefixed form.
        - sourceReference (string): Source reference. Supply instead of buildingId and floorId.
        """

        kwargs.update(locals())

        metadata = {
            "tags": ["spaces", "configure", "map", "features"],
            "operation": "getOrganizationMapFeatures",
        }
        organizationId = urllib.parse.quote(str(organizationId), safe="")
        resource = f"/organizations/{organizationId}/spaces/map/features"

        query_params = [
            "networkIds",
            "buildingId",
            "floorId",
            "sourceReference",
        ]
        params = {k.strip(): v for k, v in kwargs.items() if k.strip() in query_params}

        array_params = [
            "networkIds",
        ]
        for k, v in kwargs.items():
            if k.strip() in array_params:
                params[f"{k.strip()}[]"] = kwargs[f"{k}"]
                params.pop(k.strip())

        if self._session._validate_kwargs:
            all_params = query_params + array_params
            invalid = [k for k in kwargs if k.strip() not in all_params and k != "self"]
            if invalid and self._session._logger:
                self._session._logger.warning(f"getOrganizationMapFeatures: ignoring unrecognized kwargs: {invalid}")

        return self._session.get(metadata, resource, params)

    def getOrganizationSpacesSitesBuildings(self, organizationId: str, total_pages=1, direction="next", **kwargs):
        """
        **List the buildings belonging to the organization**
        https://developer.cisco.com/meraki/api-v1/#!get-organization-spaces-sites-buildings

        - organizationId (string): Organization ID
        - total_pages (integer or string): use with perPage to get total results up to total_pages*perPage; -1 or "all" for all pages
        - direction (string): direction to paginate, either "next" (default) or "prev" page
        - perPage (integer): The number of entries per page returned. Acceptable range is 3 - 1000. Default is 1000.
        - startingAfter (string): A token used by the server to indicate the start of the page. Often this is a timestamp or an ID but it is not limited to those. This parameter should not be defined by client applications. The link for the first, last, prev, or next page in the HTTP Link header should define it.
        - endingBefore (string): A token used by the server to indicate the end of the page. Often this is a timestamp or an ID but it is not limited to those. This parameter should not be defined by client applications. The link for the first, last, prev, or next page in the HTTP Link header should define it.
        - networkIds (array): Optional parameter to filter buildings by one or more network IDs. This filter uses multiple exact matches. Maximum 100 network IDs.
        """

        kwargs.update(locals())

        metadata = {
            "tags": ["spaces", "configure", "sites", "buildings"],
            "operation": "getOrganizationSpacesSitesBuildings",
        }
        organizationId = urllib.parse.quote(str(organizationId), safe="")
        resource = f"/organizations/{organizationId}/spaces/sites/buildings"

        query_params = [
            "perPage",
            "startingAfter",
            "endingBefore",
            "networkIds",
        ]
        params = {k.strip(): v for k, v in kwargs.items() if k.strip() in query_params}

        array_params = [
            "networkIds",
        ]
        for k, v in kwargs.items():
            if k.strip() in array_params:
                params[f"{k.strip()}[]"] = kwargs[f"{k}"]
                params.pop(k.strip())

        if self._session._validate_kwargs:
            all_params = query_params + array_params
            invalid = [k for k in kwargs if k.strip() not in all_params and k != "self"]
            if invalid and self._session._logger:
                self._session._logger.warning(f"getOrganizationSpacesSitesBuildings: ignoring unrecognized kwargs: {invalid}")

        return self._session.get_pages(metadata, resource, params, total_pages, direction)

    def getOrganizationSpacesSitesFloors(self, organizationId: str, total_pages=1, direction="next", **kwargs):
        """
        **List floor plans that belong to networks you can access in the organization**
        https://developer.cisco.com/meraki/api-v1/#!get-organization-spaces-sites-floors

        - organizationId (string): Organization ID
        - total_pages (integer or string): use with perPage to get total results up to total_pages*perPage; -1 or "all" for all pages
        - direction (string): direction to paginate, either "next" (default) or "prev" page
        - perPage (integer): The number of entries per page returned. Acceptable range is 3 - 1000. Default is 1000.
        - startingAfter (string): A token used by the server to indicate the start of the page. Often this is a timestamp or an ID but it is not limited to those. This parameter should not be defined by client applications. The link for the first, last, prev, or next page in the HTTP Link header should define it.
        - endingBefore (string): A token used by the server to indicate the end of the page. Often this is a timestamp or an ID but it is not limited to those. This parameter should not be defined by client applications. The link for the first, last, prev, or next page in the HTTP Link header should define it.
        - networkIds (array): Optional parameter to filter floor plans by one or more network IDs. This filter uses multiple exact matches. Maximum 100 network IDs.
        """

        kwargs.update(locals())

        metadata = {
            "tags": ["spaces", "configure", "sites", "floors"],
            "operation": "getOrganizationSpacesSitesFloors",
        }
        organizationId = urllib.parse.quote(str(organizationId), safe="")
        resource = f"/organizations/{organizationId}/spaces/sites/floors"

        query_params = [
            "perPage",
            "startingAfter",
            "endingBefore",
            "networkIds",
        ]
        params = {k.strip(): v for k, v in kwargs.items() if k.strip() in query_params}

        array_params = [
            "networkIds",
        ]
        for k, v in kwargs.items():
            if k.strip() in array_params:
                params[f"{k.strip()}[]"] = kwargs[f"{k}"]
                params.pop(k.strip())

        if self._session._validate_kwargs:
            all_params = query_params + array_params
            invalid = [k for k in kwargs if k.strip() not in all_params and k != "self"]
            if invalid and self._session._logger:
                self._session._logger.warning(f"getOrganizationSpacesSitesFloors: ignoring unrecognized kwargs: {invalid}")

        return self._session.get_pages(metadata, resource, params, total_pages, direction)

    def getDigitalMapsUploadJobStatus(self, organizationId: str, jobId: str):
        """
        **Return the current status and result of a Digital Maps floor plan upload job created by POST /organizations/{organizationId}/spaces/sites/floors/digital-maps/upload**
        https://developer.cisco.com/meraki/api-v1/#!get-digital-maps-upload-job-status

        - organizationId (string): Organization ID
        - jobId (string): Job ID
        """

        metadata = {
            "tags": ["spaces", "monitor", "sites", "floors", "digital-maps", "jobs"],
            "operation": "getDigitalMapsUploadJobStatus",
        }
        organizationId = urllib.parse.quote(str(organizationId), safe="")
        jobId = urllib.parse.quote(str(jobId), safe="")
        resource = f"/organizations/{organizationId}/spaces/sites/floors/digital-maps/jobs/{jobId}"

        return self._session.get(metadata, resource)

    def uploadOrganizationSpacesSitesFloorsDigitalMaps(
        self, organizationId: str, network: str, attachment: str, building: str, **kwargs
    ):
        """
        **Accept a DWG or PDF floor plan using multipart/form-data and enqueue a background upload job at the supplied latitude and longitude, or the center of the building bounds**
        https://developer.cisco.com/meraki/api-v1/#!upload-organization-spaces-sites-floors-digital-maps

        - organizationId (string): Organization ID
        - network (string): JSON-serialized network reference in the multipart form part named network, for example {"id":"N_123"}.
        - attachment (string): DWG or PDF binary file sent as the multipart form field named attachment. Maximum request payload 50 MB.
        - building (string): JSON-serialized building reference in the multipart form part named building, for example {"id":"1234"}. This does not select or create a floor.
        - floorNumber (integer): Optional floor number within the building, as displayed in an elevator. Maximum 100.
        - latitude (number): Optional WGS 84 latitude in decimal degrees. Supply together with longitude; defaults to the building bounds center.
        - longitude (number): Optional WGS 84 longitude in decimal degrees. Supply together with latitude; defaults to the building bounds center.
        """

        kwargs.update(locals())

        metadata = {
            "tags": ["spaces", "configure", "sites", "floors", "digital-maps"],
            "operation": "uploadOrganizationSpacesSitesFloorsDigitalMaps",
        }
        organizationId = urllib.parse.quote(str(organizationId), safe="")
        resource = f"/organizations/{organizationId}/spaces/sites/floors/digital-maps/upload"

        body_params = [
            "network",
            "attachment",
            "building",
            "floorNumber",
            "latitude",
            "longitude",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}

        if self._session._validate_kwargs:
            all_params = [] + body_params
            invalid = [k for k in kwargs if k.strip() not in all_params and k != "self"]
            if invalid and self._session._logger:
                self._session._logger.warning(
                    f"uploadOrganizationSpacesSitesFloorsDigitalMaps: ignoring unrecognized kwargs: {invalid}"
                )

        return self._session.post(metadata, resource, payload)

    def getOrganizationSpacesSitesOverview(self, organizationId: str, **kwargs):
        """
        **Get point-in-time overview statistics for buildings, floors, maps, and wireless AP and camera placement**
        https://developer.cisco.com/meraki/api-v1/#!get-organization-spaces-sites-overview

        - organizationId (string): Organization ID
        - networkIds (array): Optional parameter to filter statistics by one or more network IDs. This filter uses multiple exact matches. Maximum 100 network IDs.
        """

        kwargs.update(locals())

        metadata = {
            "tags": ["spaces", "monitor", "sites", "overview"],
            "operation": "getOrganizationSpacesSitesOverview",
        }
        organizationId = urllib.parse.quote(str(organizationId), safe="")
        resource = f"/organizations/{organizationId}/spaces/sites/overview"

        query_params = [
            "networkIds",
        ]
        params = {k.strip(): v for k, v in kwargs.items() if k.strip() in query_params}

        array_params = [
            "networkIds",
        ]
        for k, v in kwargs.items():
            if k.strip() in array_params:
                params[f"{k.strip()}[]"] = kwargs[f"{k}"]
                params.pop(k.strip())

        if self._session._validate_kwargs:
            all_params = query_params + array_params
            invalid = [k for k in kwargs if k.strip() not in all_params and k != "self"]
            if invalid and self._session._logger:
                self._session._logger.warning(f"getOrganizationSpacesSitesOverview: ignoring unrecognized kwargs: {invalid}")

        return self._session.get(metadata, resource, params)
