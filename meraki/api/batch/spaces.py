import urllib


class ActionBatchSpaces:
    def __init__(self):
        super().__init__()

    def updateNetworkSpacesAuth(self, networkId: str, **kwargs):
        """
        **Set the Spaces token**
        https://developer.cisco.com/meraki/api-v1/#!update-network-spaces-auth

        - networkId (string): Network ID
        - token (object): The token from Spaces
        """

        kwargs.update(locals())

        networkId = urllib.parse.quote(networkId, safe="")
        resource = f"/networks/{networkId}/spaces/auth"

        body_params = [
            "token",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def createNetworkSpacesSitesBuilding(self, networkId: str, name: str, bounds: dict, **kwargs):
        """
        **Create a new building**
        https://developer.cisco.com/meraki/api-v1/#!create-network-spaces-sites-building

        - networkId (string): Network ID
        - name (string): The name of the building
        - bounds (object): Geographic bounding box for the building, expressed as north-east and south-west corner coordinates.
        """

        kwargs = locals()

        networkId = urllib.parse.quote(networkId, safe="")
        resource = f"/networks/{networkId}/spaces/sites/buildings"

        body_params = [
            "name",
            "bounds",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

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

        networkId = urllib.parse.quote(networkId, safe="")
        buildingId = urllib.parse.quote(buildingId, safe="")
        resource = f"/networks/{networkId}/spaces/sites/buildings/{buildingId}"

        body_params = [
            "name",
            "bounds",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def deleteNetworkSpacesSitesBuilding(self, networkId: str, buildingId: str):
        """
        **Delete a building and all floors assigned to it.**
        https://developer.cisco.com/meraki/api-v1/#!delete-network-spaces-sites-building

        - networkId (string): Network ID
        - buildingId (string): Building ID
        """

        networkId = urllib.parse.quote(networkId, safe="")
        buildingId = urllib.parse.quote(buildingId, safe="")
        resource = f"/networks/{networkId}/spaces/sites/buildings/{buildingId}"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def createNetworkSpacesSitesFloor(
        self, networkId: str, name: str, floorHeight: float, shortName: str, coordinates: dict, floorNumber: int, **kwargs
    ):
        """
        **Create a floor and upload its floor plan. Either 'coordinates.center' or two adjacent corners (e.g. 'coordinates.top.left' and 'coordinates.bottom.left') must be specified to place the floor plan. Supply base64 'image.contents' to upload an image directly, or supply 'digitalMaps' to download its generated image by source, store it as the floor plan, and publish the standard map. Floor numbers must be unique within a building. Images are limited to 10 MB. Returns 201 with the created floor.**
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

        networkId = urllib.parse.quote(networkId, safe="")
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
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def updateNetworkSpacesSitesFloor(self, networkId: str, floorId: str, **kwargs):
        """
        **Update a floor plan's geolocation and other meta data. Only the fields you include are updated; any field you omit keeps its existing value. Floors cannot be moved to a different building after assignment. Floor numbers must be unique within a building when changed.**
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

        networkId = urllib.parse.quote(networkId, safe="")
        floorId = urllib.parse.quote(floorId, safe="")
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
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def deleteNetworkSpacesSitesFloor(self, networkId: str, floorId: str):
        """
        **Delete a floor plan. This permanently removes the floor plan and its stored image from the network and detaches it from any building it was assigned to. This action cannot be undone.**
        https://developer.cisco.com/meraki/api-v1/#!delete-network-spaces-sites-floor

        - networkId (string): Network ID
        - floorId (string): Floor ID
        """

        networkId = urllib.parse.quote(networkId, safe="")
        floorId = urllib.parse.quote(floorId, safe="")
        resource = f"/networks/{networkId}/spaces/sites/floors/{floorId}"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def removeOrganizationSpacesIntegration(self, organizationId: str):
        """
        **Remove the Spaces integration from Meraki**
        https://developer.cisco.com/meraki/api-v1/#!remove-organization-spaces-integration

        - organizationId (string): Organization ID
        """

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/spaces/integration/remove"

        action = {
            "resource": resource,
            "operation": "integration",
        }
        return action
