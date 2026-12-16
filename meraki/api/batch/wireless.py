import urllib


class ActionBatchWireless:
    def __init__(self):
        super().__init__()

    def updateDeviceWirelessAlternateManagementInterfaceIpv6(self, serial: str, **kwargs):
        """
        **Update alternate management interface IPv6 address**
        https://developer.cisco.com/meraki/api-v1/#!update-device-wireless-alternate-management-interface-ipv-6

        - serial (string): Serial
        - addresses (array): configured alternate management interface addresses
        """

        kwargs.update(locals())

        serial = urllib.parse.quote(serial, safe="")
        resource = f"/devices/{serial}/wireless/alternateManagementInterface/ipv6"

        body_params = [
            "addresses",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def updateDeviceWirelessBluetoothSettings(self, serial: str, **kwargs):
        """
        **Update the bluetooth settings for a wireless device**
        https://developer.cisco.com/meraki/api-v1/#!update-device-wireless-bluetooth-settings

        - serial (string): Serial
        - uuid (string): Desired UUID of the beacon. If the value is set to null it will reset to Dashboard's
          automatically generated value.
        - major (integer): Desired major value of the beacon. If the value is set to null it will reset to
          Dashboard's automatically generated value.
        - minor (integer): Desired minor value of the beacon. If the value is set to null it will reset to
          Dashboard's automatically generated value.
        - transmit (object): Transmit settings including power, interval, and advertised power.
        """

        kwargs.update(locals())

        serial = urllib.parse.quote(serial, safe="")
        resource = f"/devices/{serial}/wireless/bluetooth/settings"

        body_params = [
            "uuid",
            "major",
            "minor",
            "transmit",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def updateDeviceWirelessElectronicShelfLabel(self, serial: str, **kwargs):
        """
        **Update the ESL settings of a device**
        https://developer.cisco.com/meraki/api-v1/#!update-device-wireless-electronic-shelf-label

        - serial (string): Serial
        - channel (string): Desired ESL channel for the device. Only configurable for devices assigned the High frequency ESL or sepioo IIoT role. Use 'Auto' (case insensitive) to use the recommended channel
        - enabled (boolean): Turn ESL features on and off for this device
        """

        kwargs.update(locals())

        serial = urllib.parse.quote(serial, safe="")
        resource = f"/devices/{serial}/wireless/electronicShelfLabel"

        body_params = [
            "channel",
            "enabled",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def updateDeviceWirelessMeshGatewaysPreferred(self, serial: str, gateways: list, **kwargs):
        """
        **Replace the complete list of preferred gateways for this device. Send an empty gateways array to clear the list. The list is ordered by priority and supports at most two gateways. **
        https://developer.cisco.com/meraki/api-v1/#!update-device-wireless-mesh-gateways-preferred

        - serial (string): Serial
        - gateways (array): Complete list of preferred gateways, ordered by priority. Each gateway must specify exactly one of serial or mac. Send an empty array to clear the list. Maximum: 2 gateways.
        """

        kwargs = locals()

        serial = urllib.parse.quote(serial, safe="")
        resource = f"/devices/{serial}/wireless/mesh/gateways/preferred"

        body_params = [
            "gateways",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def updateDeviceWirelessRadioAfcPosition(self, serial: str, **kwargs):
        """
        **Update the position attributes for this device**
        https://developer.cisco.com/meraki/api-v1/#!update-device-wireless-radio-afc-position

        - serial (string): Serial
        - height (object): Height attributes
        - gps (object): GPS attributes
        """

        kwargs.update(locals())

        serial = urllib.parse.quote(serial, safe="")
        resource = f"/devices/{serial}/wireless/radio/afc/position"

        body_params = [
            "height",
            "gps",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def updateDeviceWirelessRadioOverrides(self, serial: str, **kwargs):
        """
        **Update 2.4 GHz, 5 GHz, and 6 GHz radio settings (channel, channel width, power, and enable/disable) that override RF profiles. Read-only fields returned by this endpoint, such as 'serial', 'network', and 'radios[].band', may be included when sending a previously returned object back to this PUT endpoint and will be ignored.**
        https://developer.cisco.com/meraki/api-v1/#!update-device-wireless-radio-overrides

        - serial (string): Serial
        - rfProfile (object): This device's RF profile. If omitted, the existing RF profile assignment remains unchanged.
        - radios (array): Radio overrides. If omitted, existing per-radio override settings remain unchanged. If provided, only the radios included in the array are updated; the array does not replace the device's full existing set of radio overrides. Read-only response fields for each radio, such as 'band', may be included in the request body and are ignored.
        """

        kwargs.update(locals())

        serial = urllib.parse.quote(serial, safe="")
        resource = f"/devices/{serial}/wireless/radio/overrides"

        body_params = [
            "rfProfile",
            "radios",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def updateDeviceWirelessRadioSettings(self, serial: str, **kwargs):
        """
        **Update 2.4 GHz and 5 GHz radio settings (channel, channel width, power) that override RF profiles. For 6 GHz support or radio enable/disable, use updateDeviceWirelessRadioOverrides instead.**
        https://developer.cisco.com/meraki/api-v1/#!update-device-wireless-radio-settings

        - serial (string): Serial
        - rfProfileId (string): The ID of an RF profile to assign to the device. Omitting this parameter leaves the assigned RF profile unchanged. If the value of this parameter is null, the appropriate basic RF profile (indoor or outdoor) will be assigned to the device. Passing rfProfileId (including null) clears ALL manually configured overrides on the device (channel width, channel, power) before applying any overrides provided in the same request.
        - twoFourGhzSettings (object): Manual radio settings for 2.4 GHz. Omitting a field inside twoFourGhzSettings resets that field to auto (same as passing null).
        - fiveGhzSettings (object): Manual radio settings for 5 GHz. Omitting a field inside fiveGhzSettings resets that field to auto (same as passing null).
        """

        kwargs.update(locals())

        serial = urllib.parse.quote(serial, safe="")
        resource = f"/devices/{serial}/wireless/radio/settings"

        body_params = [
            "rfProfileId",
            "twoFourGhzSettings",
            "fiveGhzSettings",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def createNetworkWirelessAirMarshalRule(self, networkId: str, type: str, match: dict, **kwargs):
        """
        **Creates a new rule. In an action batch, mutations execute in the submitted order and commit atomically; a failure rolls back every mutation and configuration update in that batch. Completed or failed batches cannot be executed again. Air Marshal settings updates may be included in the same batch. The created rule ID is returned in the action batch createdResources list. A later action in the same batch cannot reference that generated ID.**
        https://developer.cisco.com/meraki/api-v1/#!create-network-wireless-air-marshal-rule

        - networkId (string): Network ID
        - type (string): Indicates if this rule will allow, block, or alert.
        - match (object): Object describing the rule specification.
        """

        kwargs = locals()

        if "type" in kwargs:
            options = ["alert", "allow", "block"]
            assert kwargs["type"] in options, f'''"type" cannot be "{kwargs["type"]}", & must be set to one of: {options}'''

        networkId = urllib.parse.quote(networkId, safe="")
        resource = f"/networks/{networkId}/wireless/airMarshal/rules"

        body_params = [
            "type",
            "match",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def updateNetworkWirelessAirMarshalRule(self, networkId: str, ruleId: str, **kwargs):
        """
        **Update a rule. In an action batch, mutations execute in the submitted order and commit atomically; a failure rolls back every mutation and configuration update in that batch. Completed or failed batches cannot be executed again. Air Marshal settings updates may be included in the same batch.**
        https://developer.cisco.com/meraki/api-v1/#!update-network-wireless-air-marshal-rule

        - networkId (string): Network ID
        - ruleId (string): Rule ID
        - type (string): Indicates if this rule will allow, block, or alert.
        - match (object): Object describing the rule specification.
        """

        kwargs.update(locals())

        if "type" in kwargs:
            options = ["alert", "allow", "block"]
            assert kwargs["type"] in options, f'''"type" cannot be "{kwargs["type"]}", & must be set to one of: {options}'''

        networkId = urllib.parse.quote(networkId, safe="")
        ruleId = urllib.parse.quote(ruleId, safe="")
        resource = f"/networks/{networkId}/wireless/airMarshal/rules/{ruleId}"

        body_params = [
            "type",
            "match",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def deleteNetworkWirelessAirMarshalRule(self, networkId: str, ruleId: str):
        """
        **Delete an Air Marshal rule. In an action batch, mutations execute in the submitted order and commit atomically; a failure rolls back every mutation and configuration update in that batch. Completed or failed batches cannot be executed again. Air Marshal settings updates may be included in the same batch.**
        https://developer.cisco.com/meraki/api-v1/#!delete-network-wireless-air-marshal-rule

        - networkId (string): Network ID
        - ruleId (string): Rule ID
        """

        networkId = urllib.parse.quote(networkId, safe="")
        ruleId = urllib.parse.quote(ruleId, safe="")
        resource = f"/networks/{networkId}/wireless/airMarshal/rules/{ruleId}"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def updateNetworkWirelessAirMarshalSettings(self, networkId: str, **kwargs):
        """
        **Updates Air Marshal settings. Omitting an optional setting leaves its saved value unchanged.**
        https://developer.cisco.com/meraki/api-v1/#!update-network-wireless-air-marshal-settings

        - networkId (string): Network ID
        - defaultPolicy (string): Allows clients to access rogue networks. Blocked by default.
        """

        kwargs.update(locals())

        if "defaultPolicy" in kwargs:
            options = ["allow", "block"]
            assert kwargs["defaultPolicy"] in options, (
                f'''"defaultPolicy" cannot be "{kwargs["defaultPolicy"]}", & must be set to one of: {options}'''
            )

        networkId = urllib.parse.quote(networkId, safe="")
        resource = f"/networks/{networkId}/wireless/airMarshal/settings"

        body_params = [
            "defaultPolicy",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def updateNetworkWirelessAlternateManagementInterface(self, networkId: str, **kwargs):
        """
        **Update alternate management interface and device static IP**
        https://developer.cisco.com/meraki/api-v1/#!update-network-wireless-alternate-management-interface

        - networkId (string): Network ID
        - enabled (boolean): Boolean value to enable or disable alternate management interface
        - vlanId (integer): Alternate management interface VLAN, must be between 1 and 4094
        - protocols (array): Can be one or more of the following values: 'radius', 'snmp', 'syslog' or 'ldap'
        - accessPoints (array): Array of access point serial number and IP assignment. Note: accessPoints IP assignment is not applicable for template networks, in other words, do not put 'accessPoints' in the body when updating template networks. Also, an empty 'accessPoints' array will remove all previous static IP assignments
        """

        kwargs.update(locals())

        networkId = urllib.parse.quote(networkId, safe="")
        resource = f"/networks/{networkId}/wireless/alternateManagementInterface"

        body_params = [
            "enabled",
            "vlanId",
            "protocols",
            "accessPoints",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def updateNetworkWirelessBilling(self, networkId: str, **kwargs):
        """
        **Update the billing settings**
        https://developer.cisco.com/meraki/api-v1/#!update-network-wireless-billing

        - networkId (string): Network ID
        - currency (string): The currency code of this node group's billing plans
        - plans (array): Array of billing plans in the node group. (Can configure a maximum of 5)
        """

        kwargs.update(locals())

        networkId = urllib.parse.quote(networkId, safe="")
        resource = f"/networks/{networkId}/wireless/billing"

        body_params = [
            "currency",
            "plans",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def batchNetworkWirelessDevicesIotRolesUpdate(self, networkId: str, items: list, **kwargs):
        """
        **Batch update IoT roles for a list of devices in a network**
        https://developer.cisco.com/meraki/api-v1/#!batch-network-wireless-devices-iot-roles-update

        - networkId (string): Network ID
        - items (array): List of device IoT role assignments to update (max 100)
        """

        kwargs = locals()

        networkId = urllib.parse.quote(networkId, safe="")
        resource = f"/networks/{networkId}/wireless/devices/iot/roles/batchUpdate"

        body_params = [
            "items",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "batch_update",
            "body": payload,
        }
        return action

    def updateNetworkWirelessElectronicShelfLabel(self, networkId: str, **kwargs):
        """
        **Update the ESL settings of a wireless network**
        https://developer.cisco.com/meraki/api-v1/#!update-network-wireless-electronic-shelf-label

        - networkId (string): Network ID
        - hostname (string): Desired ESL hostname of the network
        - enabled (boolean): Turn ESL features on and off for this network
        - mode (string): Electronic shelf label mode of the network. Valid options are 'Bluetooth', 'high frequency'
        - sepioo (object): sepioo IIoT settings
        """

        kwargs.update(locals())

        if "mode" in kwargs:
            options = ["Bluetooth", "high frequency"]
            assert kwargs["mode"] in options, f'''"mode" cannot be "{kwargs["mode"]}", & must be set to one of: {options}'''

        networkId = urllib.parse.quote(networkId, safe="")
        resource = f"/networks/{networkId}/wireless/electronicShelfLabel"

        body_params = [
            "hostname",
            "enabled",
            "mode",
            "sepioo",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def createNetworkWirelessEthernetPortsProfile(self, networkId: str, name: str, ports: list, **kwargs):
        """
        **Create an AP port profile**
        https://developer.cisco.com/meraki/api-v1/#!create-network-wireless-ethernet-ports-profile

        - networkId (string): Network ID
        - name (string): AP port profile name
        - ports (array): AP ports configuration
        - usbPorts (array): AP usb ports configuration
        - security (object): AP port security configuration
        """

        kwargs.update(locals())

        networkId = urllib.parse.quote(networkId, safe="")
        resource = f"/networks/{networkId}/wireless/ethernet/ports/profiles"

        body_params = [
            "name",
            "ports",
            "usbPorts",
            "security",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def assignNetworkWirelessEthernetPortsProfiles(self, networkId: str, serials: list, profileId: str, **kwargs):
        """
        **Assign AP port profile to list of APs**
        https://developer.cisco.com/meraki/api-v1/#!assign-network-wireless-ethernet-ports-profiles

        - networkId (string): Network ID
        - serials (array): List of AP serials
        - profileId (string): AP profile ID
        """

        kwargs = locals()

        networkId = urllib.parse.quote(networkId, safe="")
        resource = f"/networks/{networkId}/wireless/ethernet/ports/profiles/assign"

        body_params = [
            "serials",
            "profileId",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "aps",
            "body": payload,
        }
        return action

    def setNetworkWirelessEthernetPortsProfilesDefault(self, networkId: str, profileId: str, **kwargs):
        """
        **Set the AP port profile to be default for this network**
        https://developer.cisco.com/meraki/api-v1/#!set-network-wireless-ethernet-ports-profiles-default

        - networkId (string): Network ID
        - profileId (string): AP profile ID
        """

        kwargs = locals()

        networkId = urllib.parse.quote(networkId, safe="")
        resource = f"/networks/{networkId}/wireless/ethernet/ports/profiles/setDefault"

        body_params = [
            "profileId",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "default",
            "body": payload,
        }
        return action

    def updateNetworkWirelessEthernetPortsProfile(self, networkId: str, profileId: str, **kwargs):
        """
        **Update the AP port profile by ID for this network**
        https://developer.cisco.com/meraki/api-v1/#!update-network-wireless-ethernet-ports-profile

        - networkId (string): Network ID
        - profileId (string): Profile ID
        - name (string): AP port profile name
        - ports (array): AP ports configuration
        - usbPorts (array): AP usb ports configuration
        - security (object): AP port security configuration
        """

        kwargs.update(locals())

        networkId = urllib.parse.quote(networkId, safe="")
        profileId = urllib.parse.quote(profileId, safe="")
        resource = f"/networks/{networkId}/wireless/ethernet/ports/profiles/{profileId}"

        body_params = [
            "name",
            "ports",
            "usbPorts",
            "security",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def deleteNetworkWirelessEthernetPortsProfile(self, networkId: str, profileId: str):
        """
        **Delete an AP port profile**
        https://developer.cisco.com/meraki/api-v1/#!delete-network-wireless-ethernet-ports-profile

        - networkId (string): Network ID
        - profileId (string): Profile ID
        """

        networkId = urllib.parse.quote(networkId, safe="")
        profileId = urllib.parse.quote(profileId, safe="")
        resource = f"/networks/{networkId}/wireless/ethernet/ports/profiles/{profileId}"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def updateNetworkWirelessIotRoles(self, networkId: str, roles: dict, **kwargs):
        """
        **Update the IoT roles for a wireless network**
        https://developer.cisco.com/meraki/api-v1/#!update-network-wireless-iot-roles

        - networkId (string): Network ID
        - roles (object): IoT roles configuration
        """

        kwargs = locals()

        networkId = urllib.parse.quote(networkId, safe="")
        resource = f"/networks/{networkId}/wireless/iot/roles"

        body_params = [
            "roles",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def updateNetworkWirelessLocationAssetTrackingFloorPlan(self, networkId: str, floorPlanId: str, enabled: bool, **kwargs):
        """
        **Update asset tracking settings for a specific floor plan.**
        https://developer.cisco.com/meraki/api-v1/#!update-network-wireless-location-asset-tracking-floor-plan

        - networkId (string): Network ID
        - floorPlanId (string): Floor plan ID
        - enabled (boolean): Enable or disable asset tracking for this floor plan
        - webhook (object): Webhook configuration for asset tracking events
        """

        kwargs.update(locals())

        networkId = urllib.parse.quote(networkId, safe="")
        floorPlanId = urllib.parse.quote(floorPlanId, safe="")
        resource = f"/networks/{networkId}/wireless/location/assetTracking/floorPlans/{floorPlanId}"

        body_params = [
            "enabled",
            "webhook",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def deleteNetworkWirelessLocationAssetTrackingFloorPlanGroups(self, networkId: str, floorPlanId: str):
        """
        **Delete all the asset tracking groups for a floor plan in a network. It also deletes the asset tracking group nodes for all the nodes assigned to that floor plan at the moment of deletion.**
        https://developer.cisco.com/meraki/api-v1/#!delete-network-wireless-location-asset-tracking-floor-plan-groups

        - networkId (string): Network ID
        - floorPlanId (string): Floor plan ID
        """

        networkId = urllib.parse.quote(networkId, safe="")
        floorPlanId = urllib.parse.quote(floorPlanId, safe="")
        resource = f"/networks/{networkId}/wireless/location/assetTracking/floorPlans/{floorPlanId}/groups"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def createNetworkWirelessLocationAssetTrackingFloorPlanGroupsBatchCreate(
        self, networkId: str, floorPlanId: str, groups: list, **kwargs
    ):
        """
        **Create asset tracking groups for a floor plan in a network**
        https://developer.cisco.com/meraki/api-v1/#!create-network-wireless-location-asset-tracking-floor-plan-groups-batch-create

        - networkId (string): Network ID
        - floorPlanId (string): Floor plan ID
        - groups (array): List of groups to create. Up to 1000 groups can be provided in a request.
        """

        kwargs = locals()

        networkId = urllib.parse.quote(networkId, safe="")
        floorPlanId = urllib.parse.quote(floorPlanId, safe="")
        resource = f"/networks/{networkId}/wireless/location/assetTracking/floorPlans/{floorPlanId}/groups/batchCreate"

        body_params = [
            "groups",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def createNetworkWirelessLocationRangingJobsBatch(self, networkId: str, jobs: list, **kwargs):
        """
        **Schedule ranging jobs for one or more floor plans in a network**
        https://developer.cisco.com/meraki/api-v1/#!create-network-wireless-location-ranging-jobs-batch

        - networkId (string): Network ID
        - jobs (array): List of ranging jobs to create. Up to 100 jobs can be provided in a request.
        """

        kwargs = locals()

        networkId = urllib.parse.quote(networkId, safe="")
        resource = f"/networks/{networkId}/wireless/location/ranging/jobs/batch"

        body_params = [
            "jobs",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def updateNetworkWirelessLocationScanning(self, networkId: str, **kwargs):
        """
        **Change scanning API settings**
        https://developer.cisco.com/meraki/api-v1/#!update-network-wireless-location-scanning

        - networkId (string): Network ID
        - enabled (boolean): Collect location and scanning analytics
        - api (object): Enable push API for scanning events, analytics must be enabled
        """

        kwargs.update(locals())

        networkId = urllib.parse.quote(networkId, safe="")
        resource = f"/networks/{networkId}/wireless/location/scanning"

        body_params = [
            "enabled",
            "api",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def updateNetworkWirelessLocationWayfinding(self, networkId: str, **kwargs):
        """
        **Change client wayfinding settings**
        https://developer.cisco.com/meraki/api-v1/#!update-network-wireless-location-wayfinding

        - networkId (string): Network ID
        - enabled (boolean): Whether to enable client wayfinding on that network (only supported on Wireless networks).
        - maintenanceWindow (object): Maintenance window during which optimization might take place to improve location accuracy.
        """

        kwargs.update(locals())

        networkId = urllib.parse.quote(networkId, safe="")
        resource = f"/networks/{networkId}/wireless/location/wayfinding"

        body_params = [
            "enabled",
            "maintenanceWindow",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def updateNetworkWirelessOpportunisticPcap(self, networkId: str, **kwargs):
        """
        **Update the Opportunistic Pcap settings for a wireless network**
        https://developer.cisco.com/meraki/api-v1/#!update-network-wireless-opportunistic-pcap

        - networkId (string): Network ID
        - enablement (object): Enablement settings
        """

        kwargs.update(locals())

        networkId = urllib.parse.quote(networkId, safe="")
        resource = f"/networks/{networkId}/wireless/opportunisticPcap"

        body_params = [
            "enablement",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "factory",
            "body": payload,
        }
        return action

    def updateNetworkWirelessRadioAutoRf(self, networkId: str, **kwargs):
        """
        **Update the AutoRF settings for a wireless network**
        https://developer.cisco.com/meraki/api-v1/#!update-network-wireless-radio-auto-rf

        - networkId (string): Network ID
        - busyHour (object): Busy Hour settings
        - channel (object): Channel settings
        - fra (object): FRA settings
        - aiRrm (object): AI-RRM settings
        """

        kwargs.update(locals())

        networkId = urllib.parse.quote(networkId, safe="")
        resource = f"/networks/{networkId}/wireless/radio/autoRf"

        body_params = [
            "busyHour",
            "channel",
            "fra",
            "aiRrm",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def updateNetworkWirelessRadioRrm(self, networkId: str, **kwargs):
        """
        **Update the AutoRF settings for a wireless network**
        https://developer.cisco.com/meraki/api-v1/#!update-network-wireless-radio-rrm

        - networkId (string): Network ID
        - busyHour (object): Busy Hour settings
        - channel (object): Channel settings
        - fra (object): FRA settings
        - ai (object): AI settings
        """

        kwargs.update(locals())

        networkId = urllib.parse.quote(networkId, safe="")
        resource = f"/networks/{networkId}/wireless/radio/rrm"

        body_params = [
            "busyHour",
            "channel",
            "fra",
            "ai",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def createNetworkWirelessRfProfile(self, networkId: str, name: str, bandSelectionType: str, **kwargs):
        """
        **Creates new RF profile for this network**
        https://developer.cisco.com/meraki/api-v1/#!create-network-wireless-rf-profile

        - networkId (string): Network ID
        - name (string): The name of the new profile. Must be unique. This param is required on creation.
        - bandSelectionType (string): Band selection can be set to either 'ssid' or 'ap'. This param is required on creation.
        - clientBalancingEnabled (boolean): Steers client to best available access point. Can be either true or false. Defaults to true.
        - minBitrateType (string): Minimum bitrate can be set to either 'band' or 'ssid'. Defaults to band.
        - apBandSettings (object): Settings that will be enabled if selectionType is set to 'ap'.
        - twoFourGhzSettings (object): Settings related to 2.4Ghz band
        - fiveGhzSettings (object): Settings related to 5Ghz band
        - sixGhzSettings (object): Settings related to 6Ghz band. Only applicable to networks with 6Ghz capable APs
        - transmission (object): Settings related to radio transmission.
        - perSsidSettings (object): Per-SSID radio settings by number.
        - flexRadios (object): Flex radio settings.
        - dot11be (object): 802.11be settings
        """

        kwargs.update(locals())

        if "minBitrateType" in kwargs:
            options = ["band", "ssid"]
            assert kwargs["minBitrateType"] in options, (
                f'''"minBitrateType" cannot be "{kwargs["minBitrateType"]}", & must be set to one of: {options}'''
            )
        if "bandSelectionType" in kwargs:
            options = ["ap", "ssid"]
            assert kwargs["bandSelectionType"] in options, (
                f'''"bandSelectionType" cannot be "{kwargs["bandSelectionType"]}", & must be set to one of: {options}'''
            )

        networkId = urllib.parse.quote(networkId, safe="")
        resource = f"/networks/{networkId}/wireless/rfProfiles"

        body_params = [
            "name",
            "clientBalancingEnabled",
            "minBitrateType",
            "bandSelectionType",
            "apBandSettings",
            "twoFourGhzSettings",
            "fiveGhzSettings",
            "sixGhzSettings",
            "transmission",
            "perSsidSettings",
            "flexRadios",
            "dot11be",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def updateNetworkWirelessRfProfile(self, networkId: str, rfProfileId: str, **kwargs):
        """
        **Updates specified RF profile for this network. Note: built-in RF profiles can only be assigned as a default, and its attributes are immutable**
        https://developer.cisco.com/meraki/api-v1/#!update-network-wireless-rf-profile

        - networkId (string): Network ID
        - rfProfileId (string): Rf profile ID
        - name (string): The name of the new profile. Must be unique.
        - isIndoorDefault (boolean): Set this profile as the default indoor rf profile. If the profile ID is one of 'indoor' or 'outdoor', then a new profile will be created from the respective ID and set as the default
        - isOutdoorDefault (boolean): Set this profile as the default outdoor rf profile. If the profile ID is one of 'indoor' or 'outdoor', then a new profile will be created from the respective ID and set as the default
        - clientBalancingEnabled (boolean): Steers client to best available access point. Can be either true or false.
        - minBitrateType (string): Minimum bitrate can be set to either 'band' or 'ssid'.
        - bandSelectionType (string): Band selection can be set to either 'ssid' or 'ap'.
        - apBandSettings (object): Settings that will be enabled if selectionType is set to 'ap'.
        - twoFourGhzSettings (object): Settings related to 2.4Ghz band
        - fiveGhzSettings (object): Settings related to 5Ghz band
        - sixGhzSettings (object): Settings related to 6Ghz band. Only applicable to networks with 6Ghz capable APs
        - transmission (object): Settings related to radio transmission.
        - perSsidSettings (object): Per-SSID radio settings by number.
        - flexRadios (object): Flex radio settings.
        - dot11be (object): 802.11be settings
        """

        kwargs.update(locals())

        if "minBitrateType" in kwargs:
            options = ["band", "ssid"]
            assert kwargs["minBitrateType"] in options, (
                f'''"minBitrateType" cannot be "{kwargs["minBitrateType"]}", & must be set to one of: {options}'''
            )
        if "bandSelectionType" in kwargs:
            options = ["ap", "ssid"]
            assert kwargs["bandSelectionType"] in options, (
                f'''"bandSelectionType" cannot be "{kwargs["bandSelectionType"]}", & must be set to one of: {options}'''
            )

        networkId = urllib.parse.quote(networkId, safe="")
        rfProfileId = urllib.parse.quote(rfProfileId, safe="")
        resource = f"/networks/{networkId}/wireless/rfProfiles/{rfProfileId}"

        body_params = [
            "name",
            "isIndoorDefault",
            "isOutdoorDefault",
            "clientBalancingEnabled",
            "minBitrateType",
            "bandSelectionType",
            "apBandSettings",
            "twoFourGhzSettings",
            "fiveGhzSettings",
            "sixGhzSettings",
            "transmission",
            "perSsidSettings",
            "flexRadios",
            "dot11be",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def deleteNetworkWirelessRfProfile(self, networkId: str, rfProfileId: str):
        """
        **Delete a RF Profile**
        https://developer.cisco.com/meraki/api-v1/#!delete-network-wireless-rf-profile

        - networkId (string): Network ID
        - rfProfileId (string): Rf profile ID
        """

        networkId = urllib.parse.quote(networkId, safe="")
        rfProfileId = urllib.parse.quote(rfProfileId, safe="")
        resource = f"/networks/{networkId}/wireless/rfProfiles/{rfProfileId}"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def updateNetworkWirelessSettings(self, networkId: str, **kwargs):
        """
        **Update the wireless settings for a network**
        https://developer.cisco.com/meraki/api-v1/#!update-network-wireless-settings

        - networkId (string): Network ID
        - meshingEnabled (boolean): Toggle for enabling or disabling meshing in a network
        - ipv6BridgeEnabled (boolean): Toggle for enabling or disabling IPv6 bridging in a network (Note: if enabled, SSIDs must also be configured to use bridge mode)
        - locationAnalyticsEnabled (boolean): Toggle for enabling or disabling location analytics for your network
        - upgradeStrategy (string): The default strategy that network devices will use to perform an upgrade. Requires firmware version MR 26.8 or higher.
        - upgrade (object): Upgrade settings for the network
        - ledLightsOn (boolean): Toggle for enabling or disabling LED lights on all APs in the network (making them run dark)
        - multicastToUnicastConversion (object): Multicast-to-unicast conversion settings across the network
        - namedVlans (object): Named VLAN settings for wireless networks.
        """

        kwargs.update(locals())

        if "upgradeStrategy" in kwargs:
            options = ["minimizeClientDowntime", "minimizeUpgradeTime"]
            assert kwargs["upgradeStrategy"] in options, (
                f'''"upgradeStrategy" cannot be "{kwargs["upgradeStrategy"]}", & must be set to one of: {options}'''
            )

        networkId = urllib.parse.quote(networkId, safe="")
        resource = f"/networks/{networkId}/wireless/settings"

        body_params = [
            "meshingEnabled",
            "ipv6BridgeEnabled",
            "locationAnalyticsEnabled",
            "upgradeStrategy",
            "upgrade",
            "ledLightsOn",
            "multicastToUnicastConversion",
            "namedVlans",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def updateNetworkWirelessSsidsOwe(self, networkId: str, transitions: list, **kwargs):
        """
        **Update the OWE transition pairs for a network**
        https://developer.cisco.com/meraki/api-v1/#!update-network-wireless-ssids-owe

        - networkId (string): Network ID
        - transitions (array): Array of OWE transition pairs
        """

        kwargs = locals()

        networkId = urllib.parse.quote(networkId, safe="")
        resource = f"/networks/{networkId}/wireless/ssids/owe"

        body_params = [
            "transitions",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def updateNetworkWirelessSsid(self, networkId: str, number: str, **kwargs):
        """
        **Update the attributes of an MR SSID**
        https://developer.cisco.com/meraki/api-v1/#!update-network-wireless-ssid

        - networkId (string): Network ID
        - number (string): Number
        - name (string): The name of the SSID
        - enabled (boolean): Whether or not the SSID is enabled
        - localAuth (boolean): Extended local auth flag for Enterprise NAC
        - authMode (string): The association control method for the SSID ('open', 'open-enhanced', 'psk', 'open-with-radius', 'open-enhanced-with-radius', 'open-with-nac', '8021x-meraki', '8021x-nac', '8021x-radius', '8021x-google', '8021x-entra', '8021x-localradius', 'ipsk-with-radius', 'ipsk-without-radius', 'ipsk-with-nac' or 'ipsk-with-radius-easy-psk')
        - enterpriseAdminAccess (string): Whether or not an SSID is accessible by 'enterprise' administrators ('access disabled' or 'access enabled')
        - ssidAdminAccessible (boolean): SSID Administrator access status
        - encryptionMode (string): The psk encryption mode for the SSID ('wep' or 'wpa'). This param is only valid if the authMode is 'psk'
        - psk (string): The passkey for the SSID. This param is only valid if the authMode is 'psk'
        - wpaEncryptionMode (string): The types of WPA encryption. ('WPA1 only', 'WPA1 and WPA2', 'WPA2 only', 'WPA3 Transition Mode', 'WPA3 only' or 'WPA3 192-bit Security')
        - dot11w (object): The current setting for Protected Management Frames (802.11w).
        - dot11r (object): The current setting for 802.11r
        - dot11k (object): The current setting for 802.11k
        - splashPage (string): The type of splash page for the SSID ('None', 'Click-through splash page', 'Billing', 'Password-protected with Meraki RADIUS', 'Password-protected with custom RADIUS', 'Password-protected with Active Directory', 'Password-protected with LDAP', 'SMS authentication', 'Systems Manager Sentry', 'Facebook Wi-Fi', 'Google OAuth', 'Microsoft Entra ID', 'Sponsored guest' or 'Cisco ISE').This attribute is not supported for template children.
        - splashGuestSponsorDomains (array): Array of valid sponsor email domains for sponsored guest splash type.
        - oauth (object): The OAuth settings of this SSID. Only valid if splashPage is 'Google OAuth'.
        - localRadius (object): The current setting for Local Authentication, a built-in RADIUS server on the access point. Only valid if authMode is '8021x-localradius'.
        - ldap (object): The current setting for LDAP. Only valid if splashPage is 'Password-protected with LDAP'.
        - activeDirectory (object): The current setting for Active Directory. Only valid if splashPage is 'Password-protected with Active Directory'
        - radiusServers (array): The RADIUS 802.1X servers to be used for authentication. This param is only valid if the authMode is 'open-with-radius', '8021x-radius' or 'ipsk-with-radius'
        - radiusProxyEnabled (boolean): If true, Meraki devices will proxy RADIUS messages through the Meraki cloud to the configured RADIUS auth and accounting servers.
        - radiusTestingEnabled (boolean): If true, Meraki devices will periodically send Access-Request messages to configured RADIUS servers using identity 'meraki_8021x_test' to ensure that the RADIUS servers are reachable.
        - radiusCalledStationId (string): The template of the called station identifier to be used for RADIUS (ex. $NODE_MAC$:$VAP_NUM$).
        - radiusAuthenticationNasId (string): The NAS identifier to use for RADIUS authentication. With 802.11r enabled or adaptive, NAS IDs without Campus Gateway identifiers must use $NODE_MAC$, $VAP_NUM$, $VAP_NAME$, and/or custom text, and render to 1–48 bytes. When the Campus Gateway NAS ID feature is enabled on supported MR 33.2 or later firmware, SSIDs in Campus Gateway IP assignment mode can use <:cg_name>, <:cg_ip>, and <:cg_mac>. The 48-byte save validation does not apply to those templates.
        - radiusServerTimeout (integer): The amount of time for which a RADIUS client waits for a reply from the RADIUS server (must be between 1-10 seconds).
        - radiusServerAttemptsLimit (integer): The maximum number of transmit attempts after which a RADIUS server is failed over (must be between 1-5).
        - radiusFallbackEnabled (boolean): Whether or not higher priority RADIUS servers should be retried after 60 seconds.
        - radiusRadsec (object): The current settings for RADIUS RadSec
        - radiusCoaEnabled (boolean): If true, Meraki devices will act as a RADIUS Dynamic Authorization Server and will respond to RADIUS Change-of-Authorization and Disconnect messages sent by the RADIUS server.
        - radiusFailoverPolicy (string): This policy determines how authentication requests should be handled in the event that all of the configured RADIUS servers are unreachable ('Deny access' or 'Allow access')
        - radiusLoadBalancingPolicy (string): This policy determines which RADIUS server will be contacted first in an authentication attempt and the ordering of any necessary retry attempts ('Strict priority order' or 'Round robin')
        - radiusAccountingEnabled (boolean): Whether or not RADIUS accounting is enabled. This param is only valid if the authMode is 'open-with-radius', '8021x-radius' or 'ipsk-with-radius'
        - radiusAccountingServers (array): The RADIUS accounting 802.1X servers to be used for authentication. This param is only valid if the authMode is 'open-with-radius', '8021x-radius' or 'ipsk-with-radius' and radiusAccountingEnabled is 'true'
        - radiusAccountingInterimInterval (integer): The interval (in seconds) in which accounting information is updated and sent to the RADIUS accounting server.
        - radiusAttributeForGroupPolicies (string): Specify the RADIUS attribute used to look up group policies ('Filter-Id', 'Reply-Message', 'Airespace-ACL-Name' or 'Aruba-User-Role'). Access points must receive this attribute in the RADIUS Access-Accept message
        - ipAssignmentMode (string): The client IP assignment mode ('NAT mode', 'Bridge mode', 'Layer 3 roaming', 'Ethernet over GRE', 'Layer 3 roaming with a concentrator', 'VPN' or 'Campus Gateway')
        - campusGateway (object): Campus gateway settings
        - useVlanTagging (boolean): Whether or not traffic should be directed to use specific VLANs. This param is only valid if the ipAssignmentMode is 'Bridge mode' or 'Layer 3 roaming'
        - concentratorNetworkId (string): The concentrator to use when the ipAssignmentMode is 'Layer 3 roaming with a concentrator' or 'VPN'.
        - secondaryConcentratorNetworkId (string): The secondary concentrator to use when the ipAssignmentMode is 'VPN'. If configured, the APs will switch to using this concentrator if the primary concentrator is unreachable. This param is optional. ('disabled' represents no secondary concentrator.)
        - disassociateClientsOnVpnFailover (boolean): Disassociate clients when 'VPN' concentrator failover occurs in order to trigger clients to re-associate and generate new DHCP requests. This param is only valid if ipAssignmentMode is 'VPN'.
        - vlanId (integer): The VLAN ID used for VLAN tagging. This param is only valid when the ipAssignmentMode is 'Layer 3 roaming with a concentrator' or 'VPN'
        - defaultVlanId (integer): The default VLAN ID used for 'all other APs'. This param is only valid when the ipAssignmentMode is 'Bridge mode' or 'Layer 3 roaming'
        - apTagsAndVlanIds (array): The list of tags and VLAN IDs used for VLAN tagging. This param is only valid when the ipAssignmentMode is 'Bridge mode' or 'Layer 3 roaming'
        - walledGardenEnabled (boolean): Allow access to a configurable list of IP ranges, which users may access prior to sign-on.
        - walledGardenRanges (array): Specify your walled garden by entering an array of addresses, ranges using CIDR notation, domain names, and domain wildcards (e.g. '192.168.1.1/24', '192.168.37.10/32', 'www.yahoo.com', '*.google.com']). Meraki's splash page is automatically included in your walled garden.
        - gre (object): Ethernet over GRE settings
        - radiusOverride (boolean): If true, the RADIUS response can override VLAN tag. This is not valid when ipAssignmentMode is 'NAT mode'.
        - radiusGuestVlanEnabled (boolean): Whether or not RADIUS Guest VLAN is enabled. This param is only valid if the authMode is 'open-with-radius' and addressing mode is not set to 'isolated' or 'nat' mode
        - radiusGuestVlanId (integer): VLAN ID of the RADIUS Guest VLAN. This param is only valid if the authMode is 'open-with-radius' and addressing mode is not set to 'isolated' or 'nat' mode
        - minBitrate (number): The minimum bitrate in Mbps of this SSID in the default indoor RF profile. ('1', '2', '5.5', '6', '9', '11', '12', '18', '24', '36', '48' or '54')
        - bandSelection (string): The client-serving radio frequencies of this SSID in the default indoor RF profile. ('Dual band operation', '5 GHz band only' or 'Dual band operation with Band Steering')
        - perClientBandwidthLimitUp (integer): The upload bandwidth limit in Kbps. (0 represents no limit.)
        - perClientBandwidthLimitDown (integer): The download bandwidth limit in Kbps. (0 represents no limit.)
        - perSsidBandwidthLimitUp (integer): The total upload bandwidth limit in Kbps. (0 represents no limit.)
        - perSsidBandwidthLimitDown (integer): The total download bandwidth limit in Kbps. (0 represents no limit.)
        - lanIsolationEnabled (boolean): Boolean indicating whether Layer 2 LAN isolation should be enabled or disabled. Only configurable when ipAssignmentMode is 'Bridge mode'.
        - visible (boolean): Boolean indicating whether APs should advertise or hide this SSID. APs will only broadcast this SSID if set to true
        - availableOnAllAps (boolean): Boolean indicating whether all APs should broadcast the SSID or if it should be restricted to APs matching any availability tags. Can only be false if the SSID has availability tags.
        - availabilityTags (array): Accepts a list of tags for this SSID. If availableOnAllAps is false, then the SSID will only be broadcast by APs with tags matching any of the tags in this list.
        - adaptivePolicyGroupId (string): Adaptive policy group ID this SSID is assigned to.
        - mandatoryDhcpEnabled (boolean): If true, Mandatory DHCP will enforce that clients connecting to this SSID must use the IP address assigned by the DHCP server. Clients who use a static IP address won't be able to associate.
        - adultContentFilteringEnabled (boolean): Boolean indicating whether or not adult content will be blocked
        - dnsRewrite (object): DNS servers rewrite settings
        - speedBurst (object): The SpeedBurst setting for this SSID'
        - namedVlans (object): Named VLAN settings.
        - security (object): Security settings for the SSID
        - localAuthFallback (object): The current configuration for Local Authentication Fallback. Enables the Access Point (AP) to store client authentication data for a specified duration that can be adjusted as needed.
        - radiusAccountingStartDelay (integer): The delay (in seconds) before sending the first RADIUS accounting start message. Must be between 0 and 60 seconds.
        """

        kwargs.update(locals())

        if "authMode" in kwargs:
            options = [
                "8021x-entra",
                "8021x-google",
                "8021x-localradius",
                "8021x-meraki",
                "8021x-nac",
                "8021x-radius",
                "ipsk-with-nac",
                "ipsk-with-radius",
                "ipsk-with-radius-easy-psk",
                "ipsk-without-radius",
                "open",
                "open-enhanced",
                "open-enhanced-with-radius",
                "open-with-nac",
                "open-with-radius",
                "psk",
            ]
            assert kwargs["authMode"] in options, (
                f'''"authMode" cannot be "{kwargs["authMode"]}", & must be set to one of: {options}'''
            )
        if "enterpriseAdminAccess" in kwargs:
            options = ["access disabled", "access enabled"]
            assert kwargs["enterpriseAdminAccess"] in options, (
                f'''"enterpriseAdminAccess" cannot be "{kwargs["enterpriseAdminAccess"]}", & must be set to one of: {options}'''
            )
        if "encryptionMode" in kwargs:
            options = ["open", "wep", "wpa", "wpa-eap"]
            assert kwargs["encryptionMode"] in options, (
                f'''"encryptionMode" cannot be "{kwargs["encryptionMode"]}", & must be set to one of: {options}'''
            )
        if "wpaEncryptionMode" in kwargs:
            options = ["WPA1 and WPA2", "WPA1 only", "WPA2 only", "WPA3 192-bit Security", "WPA3 Transition Mode", "WPA3 only"]
            assert kwargs["wpaEncryptionMode"] in options, (
                f'''"wpaEncryptionMode" cannot be "{kwargs["wpaEncryptionMode"]}", & must be set to one of: {options}'''
            )
        if "splashPage" in kwargs:
            options = [
                "Billing",
                "Cisco ISE",
                "Click-through splash page",
                "Facebook Wi-Fi",
                "Google OAuth",
                "Microsoft Entra ID",
                "None",
                "Password-protected with Active Directory",
                "Password-protected with LDAP",
                "Password-protected with Meraki RADIUS",
                "Password-protected with custom RADIUS",
                "SMS authentication",
                "Sponsored guest",
                "Systems Manager Sentry",
            ]
            assert kwargs["splashPage"] in options, (
                f'''"splashPage" cannot be "{kwargs["splashPage"]}", & must be set to one of: {options}'''
            )
        if "radiusFailoverPolicy" in kwargs:
            options = ["Allow access", "Deny access"]
            assert kwargs["radiusFailoverPolicy"] in options, (
                f'''"radiusFailoverPolicy" cannot be "{kwargs["radiusFailoverPolicy"]}", & must be set to one of: {options}'''
            )
        if "radiusLoadBalancingPolicy" in kwargs:
            options = ["Round robin", "Strict priority order"]
            assert kwargs["radiusLoadBalancingPolicy"] in options, (
                f'''"radiusLoadBalancingPolicy" cannot be "{kwargs["radiusLoadBalancingPolicy"]}", & must be set to one of: {options}'''
            )
        if "radiusAttributeForGroupPolicies" in kwargs:
            options = ["Airespace-ACL-Name", "Aruba-User-Role", "Filter-Id", "Reply-Message"]
            assert kwargs["radiusAttributeForGroupPolicies"] in options, (
                f'''"radiusAttributeForGroupPolicies" cannot be "{kwargs["radiusAttributeForGroupPolicies"]}", & must be set to one of: {options}'''
            )

        networkId = urllib.parse.quote(networkId, safe="")
        number = urllib.parse.quote(number, safe="")
        resource = f"/networks/{networkId}/wireless/ssids/{number}"

        body_params = [
            "name",
            "enabled",
            "localAuth",
            "authMode",
            "enterpriseAdminAccess",
            "ssidAdminAccessible",
            "encryptionMode",
            "psk",
            "wpaEncryptionMode",
            "dot11w",
            "dot11r",
            "dot11k",
            "splashPage",
            "splashGuestSponsorDomains",
            "oauth",
            "localRadius",
            "ldap",
            "activeDirectory",
            "radiusServers",
            "radiusProxyEnabled",
            "radiusTestingEnabled",
            "radiusCalledStationId",
            "radiusAuthenticationNasId",
            "radiusServerTimeout",
            "radiusServerAttemptsLimit",
            "radiusFallbackEnabled",
            "radiusRadsec",
            "radiusCoaEnabled",
            "radiusFailoverPolicy",
            "radiusLoadBalancingPolicy",
            "radiusAccountingEnabled",
            "radiusAccountingServers",
            "radiusAccountingInterimInterval",
            "radiusAttributeForGroupPolicies",
            "ipAssignmentMode",
            "campusGateway",
            "useVlanTagging",
            "concentratorNetworkId",
            "secondaryConcentratorNetworkId",
            "disassociateClientsOnVpnFailover",
            "vlanId",
            "defaultVlanId",
            "apTagsAndVlanIds",
            "walledGardenEnabled",
            "walledGardenRanges",
            "gre",
            "radiusOverride",
            "radiusGuestVlanEnabled",
            "radiusGuestVlanId",
            "minBitrate",
            "bandSelection",
            "perClientBandwidthLimitUp",
            "perClientBandwidthLimitDown",
            "perSsidBandwidthLimitUp",
            "perSsidBandwidthLimitDown",
            "lanIsolationEnabled",
            "visible",
            "availableOnAllAps",
            "availabilityTags",
            "adaptivePolicyGroupId",
            "mandatoryDhcpEnabled",
            "adultContentFilteringEnabled",
            "dnsRewrite",
            "speedBurst",
            "namedVlans",
            "security",
            "localAuthFallback",
            "radiusAccountingStartDelay",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def updateNetworkWirelessSsidAddressingGuards(self, networkId: str, number: str, **kwargs):
        """
        **Update the DHCP Guard and Router Advertisement (RA) Guard settings for an SSID.**
        https://developer.cisco.com/meraki/api-v1/#!update-network-wireless-ssid-addressing-guards

        - networkId (string): Network ID
        - number (string): Number
        - dhcp (object): DHCP Guard configuration for the SSID.
        - ra (object): Router Advertisement (RA) Guard configuration for the SSID.
        """

        kwargs.update(locals())

        networkId = urllib.parse.quote(networkId, safe="")
        number = urllib.parse.quote(number, safe="")
        resource = f"/networks/{networkId}/wireless/ssids/{number}/addressing/guards"

        body_params = [
            "dhcp",
            "ra",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def updateNetworkWirelessSsidBonjourForwarding(self, networkId: str, number: str, **kwargs):
        """
        **Update the bonjour forwarding setting and rules for the SSID**
        https://developer.cisco.com/meraki/api-v1/#!update-network-wireless-ssid-bonjour-forwarding

        - networkId (string): Network ID
        - number (string): Number
        - enabled (boolean): If true, Bonjour forwarding is enabled on this SSID.
        - rules (array): List of bonjour forwarding rules.
        - exception (object): Bonjour forwarding exception
        """

        kwargs.update(locals())

        networkId = urllib.parse.quote(networkId, safe="")
        number = urllib.parse.quote(number, safe="")
        resource = f"/networks/{networkId}/wireless/ssids/{number}/bonjourForwarding"

        body_params = [
            "enabled",
            "rules",
            "exception",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def updateNetworkWirelessSsidDeviceTypeGroupPolicies(self, networkId: str, number: str, **kwargs):
        """
        **Update the device type group policies for the SSID**
        https://developer.cisco.com/meraki/api-v1/#!update-network-wireless-ssid-device-type-group-policies

        - networkId (string): Network ID
        - number (string): Number
        - enabled (boolean): If true, the SSID device type group policies are enabled.
        - deviceTypePolicies (array): List of device type policies.
        """

        kwargs.update(locals())

        networkId = urllib.parse.quote(networkId, safe="")
        number = urllib.parse.quote(number, safe="")
        resource = f"/networks/{networkId}/wireless/ssids/{number}/deviceTypeGroupPolicies"

        body_params = [
            "enabled",
            "deviceTypePolicies",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def updateNetworkWirelessSsidEapOverride(self, networkId: str, number: str, **kwargs):
        """
        **Update the EAP overridden parameters for an SSID.**
        https://developer.cisco.com/meraki/api-v1/#!update-network-wireless-ssid-eap-override

        - networkId (string): Network ID
        - number (string): Number
        - timeout (integer): General EAP timeout in seconds.
        - identity (object): EAP settings for identity requests.
        - maxRetries (integer): Maximum number of general EAP retries.
        - eapolKey (object): EAPOL Key settings.
        """

        kwargs.update(locals())

        networkId = urllib.parse.quote(networkId, safe="")
        number = urllib.parse.quote(number, safe="")
        resource = f"/networks/{networkId}/wireless/ssids/{number}/eapOverride"

        body_params = [
            "timeout",
            "identity",
            "maxRetries",
            "eapolKey",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def updateNetworkWirelessSsidFirewallL3FirewallRules(self, networkId: str, number: str, **kwargs):
        """
        **Update the L3 firewall rules of an SSID on an MR network**
        https://developer.cisco.com/meraki/api-v1/#!update-network-wireless-ssid-firewall-l-3-firewall-rules

        - networkId (string): Network ID
        - number (string): Number
        - rules (array): An ordered array of the firewall rules for this SSID.
        - allowLanAccess (boolean): Allow wireless client access to local LAN (boolean value - true allows access and false denies access) (optional)
        """

        kwargs.update(locals())

        networkId = urllib.parse.quote(networkId, safe="")
        number = urllib.parse.quote(number, safe="")
        resource = f"/networks/{networkId}/wireless/ssids/{number}/firewall/l3FirewallRules"

        body_params = [
            "rules",
            "allowLanAccess",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def updateNetworkWirelessSsidFirewallL7FirewallRules(self, networkId: str, number: str, **kwargs):
        """
        **Update the L7 firewall rules of an SSID on an MR network**
        https://developer.cisco.com/meraki/api-v1/#!update-network-wireless-ssid-firewall-l-7-firewall-rules

        - networkId (string): Network ID
        - number (string): Number
        - rules (array): An array of L7 firewall rules for this SSID. Rules will get applied in the same order user has specified in request. Empty array will clear the L7 firewall rule configuration.
        """

        kwargs.update(locals())

        networkId = urllib.parse.quote(networkId, safe="")
        number = urllib.parse.quote(number, safe="")
        resource = f"/networks/{networkId}/wireless/ssids/{number}/firewall/l7FirewallRules"

        body_params = [
            "rules",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def updateNetworkWirelessSsidHotspot20(self, networkId: str, number: str, **kwargs):
        """
        **Update the Hotspot 2.0 settings of an SSID**
        https://developer.cisco.com/meraki/api-v1/#!update-network-wireless-ssid-hotspot-2-0

        - networkId (string): Network ID
        - number (string): Number
        - enabled (boolean): Whether or not Hotspot 2.0 for this SSID is enabled
        - operator (object): Operator settings for this SSID
        - venue (object): Venue settings for this SSID
        - networkAccessType (string): The network type of this SSID ('Private network', 'Private network with guest access', 'Chargeable public network', 'Free public network', 'Personal device network', 'Emergency services only network', 'Test or experimental', 'Wildcard')
        - domains (array): An array of domain names
        - roamConsortOis (array): An array of roaming consortium OIs (hexadecimal number 3-5 octets in length)
        - mccMncs (array): An array of MCC/MNC pairs
        - naiRealms (array): An array of NAI realms
        """

        kwargs.update(locals())

        if "networkAccessType" in kwargs:
            options = [
                "Chargeable public network",
                "Emergency services only network",
                "Free public network",
                "Personal device network",
                "Private network",
                "Private network with guest access",
                "Test or experimental",
                "Wildcard",
            ]
            assert kwargs["networkAccessType"] in options, (
                f'''"networkAccessType" cannot be "{kwargs["networkAccessType"]}", & must be set to one of: {options}'''
            )

        networkId = urllib.parse.quote(networkId, safe="")
        number = urllib.parse.quote(number, safe="")
        resource = f"/networks/{networkId}/wireless/ssids/{number}/hotspot20"

        body_params = [
            "enabled",
            "operator",
            "venue",
            "networkAccessType",
            "domains",
            "roamConsortOis",
            "mccMncs",
            "naiRealms",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def updateNetworkWirelessSsidHttpProxies(self, number: int, networkId: str, **kwargs):
        """
        **Update the HTTP force proxy settings for an SSID.**
        https://developer.cisco.com/meraki/api-v1/#!update-network-wireless-ssid-http-proxies

        - number (integer): SSID number. Valid values are 0-14.
        - networkId (string): Network ID
        - enabled (boolean): Whether clients on the SSID are forced through the HTTP proxy.
        - server (object): HTTP proxy server that intercepted traffic is forwarded to.
        - exclusions (array): Destinations excluded from forced proxying. A supplied array replaces the list; an empty array clears it while the proxy is enabled.
        """

        kwargs.update(locals())

        number = urllib.parse.quote(number, safe="")
        networkId = urllib.parse.quote(networkId, safe="")
        resource = f"/networks/{networkId}/wireless/ssids/{number}/http/proxies"

        body_params = [
            "enabled",
            "server",
            "exclusions",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def createNetworkWirelessSsidIdentityPsk(self, networkId: str, number: str, name: str, groupPolicyId: str, **kwargs):
        """
        **Create an Identity PSK**
        https://developer.cisco.com/meraki/api-v1/#!create-network-wireless-ssid-identity-psk

        - networkId (string): Network ID
        - number (string): Number
        - name (string): The name of the Identity PSK
        - groupPolicyId (string): The group policy to be applied to clients
        - passphrase (string): The passphrase for client authentication. If left blank, one will be auto-generated.
        - expiresAt (string): Timestamp for when the Identity PSK expires. Will not expire if left blank.
        """

        kwargs.update(locals())

        networkId = urllib.parse.quote(networkId, safe="")
        number = urllib.parse.quote(number, safe="")
        resource = f"/networks/{networkId}/wireless/ssids/{number}/identityPsks"

        body_params = [
            "name",
            "passphrase",
            "groupPolicyId",
            "expiresAt",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def updateNetworkWirelessSsidIdentityPsk(self, networkId: str, number: str, identityPskId: str, **kwargs):
        """
        **Update an Identity PSK**
        https://developer.cisco.com/meraki/api-v1/#!update-network-wireless-ssid-identity-psk

        - networkId (string): Network ID
        - number (string): Number
        - identityPskId (string): Identity psk ID
        - name (string): The name of the Identity PSK
        - passphrase (string): The passphrase for client authentication
        - groupPolicyId (string): The group policy to be applied to clients
        - expiresAt (string): Timestamp for when the Identity PSK expires, or 'null' to never expire
        """

        kwargs.update(locals())

        networkId = urllib.parse.quote(networkId, safe="")
        number = urllib.parse.quote(number, safe="")
        identityPskId = urllib.parse.quote(identityPskId, safe="")
        resource = f"/networks/{networkId}/wireless/ssids/{number}/identityPsks/{identityPskId}"

        body_params = [
            "name",
            "passphrase",
            "groupPolicyId",
            "expiresAt",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def deleteNetworkWirelessSsidIdentityPsk(self, networkId: str, number: str, identityPskId: str):
        """
        **Delete an Identity PSK**
        https://developer.cisco.com/meraki/api-v1/#!delete-network-wireless-ssid-identity-psk

        - networkId (string): Network ID
        - number (string): Number
        - identityPskId (string): Identity psk ID
        """

        networkId = urllib.parse.quote(networkId, safe="")
        number = urllib.parse.quote(number, safe="")
        identityPskId = urllib.parse.quote(identityPskId, safe="")
        resource = f"/networks/{networkId}/wireless/ssids/{number}/identityPsks/{identityPskId}"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def updateNetworkWirelessSsidOpenRoaming(self, networkId: str, number: str, **kwargs):
        """
        **Update the OpenRoaming setting for the SSID**
        https://developer.cisco.com/meraki/api-v1/#!update-network-wireless-ssid-open-roaming

        - networkId (string): Network ID
        - number (string): Number
        - enabled (boolean): If true, OpenRoaming is enabled on this SSID.
        - tenantId (string): The OpenRoaming DNA Spaces tenant ID.
        """

        kwargs.update(locals())

        networkId = urllib.parse.quote(networkId, safe="")
        number = urllib.parse.quote(number, safe="")
        resource = f"/networks/{networkId}/wireless/ssids/{number}/openRoaming"

        body_params = [
            "enabled",
            "tenantId",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def updateNetworkWirelessSsidOverrides(self, networkId: str, number: str, **kwargs):
        """
        **Update the overrides for this SSID**
        https://developer.cisco.com/meraki/api-v1/#!update-network-wireless-ssid-overrides

        - networkId (string): Network ID
        - number (string): Number
        - ccxNameIeEnabled (boolean): When true, enables CCX name IE, which allows the AP to broadcast its device name as part of its beacon (as defined by the network admin in the Dashboard).
        """

        kwargs.update(locals())

        networkId = urllib.parse.quote(networkId, safe="")
        number = urllib.parse.quote(number, safe="")
        resource = f"/networks/{networkId}/wireless/ssids/{number}/overrides"

        body_params = [
            "ccxNameIeEnabled",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def updateNetworkWirelessSsidPoliciesClientExclusion(self, networkId: str, number: str, **kwargs):
        """
        **Update the client exclusion status configuration for a given SSID**
        https://developer.cisco.com/meraki/api-v1/#!update-network-wireless-ssid-policies-client-exclusion

        - networkId (string): Network ID
        - number (string): Number
        - static (object): Static client exclusion status
        - dynamic (object): Dynamic client exclusion configuration
        """

        kwargs.update(locals())

        networkId = urllib.parse.quote(networkId, safe="")
        number = urllib.parse.quote(number, safe="")
        resource = f"/networks/{networkId}/wireless/ssids/{number}/policies/clientExclusion"

        body_params = [
            "static",
            "dynamic",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def updateNetworkWirelessSsidPoliciesClientExclusionStaticExclusions(
        self, networkId: str, number: str, macs: list, **kwargs
    ):
        """
        **Replace the static client exclusion list for the given SSID (use PUT /exclusions)**
        https://developer.cisco.com/meraki/api-v1/#!update-network-wireless-ssid-policies-client-exclusion-static-exclusions

        - networkId (string): Network ID
        - number (string): Number
        - macs (array): MAC addresses to set as static exclusion list
        """

        kwargs = locals()

        networkId = urllib.parse.quote(networkId, safe="")
        number = urllib.parse.quote(number, safe="")
        resource = f"/networks/{networkId}/wireless/ssids/{number}/policies/clientExclusion/static/exclusions"

        body_params = [
            "macs",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def createNetworkWirelessSsidPoliciesClientExclusionStaticExclusionsBulkAdd(
        self, networkId: str, number: str, macs: list, **kwargs
    ):
        """
        **Add MAC addresses to the existing static client exclusion list for the given SSID (use POST /bulkAdd)**
        https://developer.cisco.com/meraki/api-v1/#!create-network-wireless-ssid-policies-client-exclusion-static-exclusions-bulk-add

        - networkId (string): Network ID
        - number (string): Number
        - macs (array): MAC addresses to add to static exclusion
        """

        kwargs = locals()

        networkId = urllib.parse.quote(networkId, safe="")
        number = urllib.parse.quote(number, safe="")
        resource = f"/networks/{networkId}/wireless/ssids/{number}/policies/clientExclusion/static/exclusions/bulkAdd"

        body_params = [
            "macs",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def createNetworkWirelessSsidPoliciesClientExclusionStaticExclusionsBulkRemove(
        self, networkId: str, number: str, macs: list, **kwargs
    ):
        """
        **Remove MAC addresses from the existing static client exclusion list for the given SSID (use POST /bulkRemove)**
        https://developer.cisco.com/meraki/api-v1/#!create-network-wireless-ssid-policies-client-exclusion-static-exclusions-bulk-remove

        - networkId (string): Network ID
        - number (string): Number
        - macs (array): MAC addresses to remove from static exclusion
        """

        kwargs = locals()

        networkId = urllib.parse.quote(networkId, safe="")
        number = urllib.parse.quote(number, safe="")
        resource = f"/networks/{networkId}/wireless/ssids/{number}/policies/clientExclusion/static/exclusions/bulkRemove"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def updateNetworkWirelessSsidSchedules(self, networkId: str, number: str, **kwargs):
        """
        **Update the outage schedule for the SSID**
        https://developer.cisco.com/meraki/api-v1/#!update-network-wireless-ssid-schedules

        - networkId (string): Network ID
        - number (string): Number
        - enabled (boolean): If true, the SSID outage schedule is enabled.
        - ranges (array): List of outage ranges. Has a start date and time, and end date and time. If this parameter is passed in along with rangesInSeconds parameter, this will take precedence.
        - rangesInSeconds (array): List of outage ranges in seconds since Sunday at Midnight. Has a start and end. If this parameter is passed in along with the ranges parameter, ranges will take precedence.
        """

        kwargs.update(locals())

        networkId = urllib.parse.quote(networkId, safe="")
        number = urllib.parse.quote(number, safe="")
        resource = f"/networks/{networkId}/wireless/ssids/{number}/schedules"

        body_params = [
            "enabled",
            "ranges",
            "rangesInSeconds",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def updateNetworkWirelessSsidSplashSettings(self, networkId: str, number: str, **kwargs):
        """
        **Modify the splash page settings for the given SSID**
        https://developer.cisco.com/meraki/api-v1/#!update-network-wireless-ssid-splash-settings

        - networkId (string): Network ID
        - number (string): Number
        - splashUrl (string): [optional] The custom splash URL of the click-through splash page. Note that the URL can be configured without necessarily being used. In order to enable the custom URL, see 'useSplashUrl'
        - useSplashUrl (boolean): [optional] Boolean indicating whether the users will be redirected to the custom splash url. A custom splash URL must be set if this is true. Note that depending on your SSID's access control settings, it may not be possible to use the custom splash URL.
        - splashTimeout (integer): Splash timeout in minutes. This will determine how often users will see the splash page.
        - redirectUrl (string): The custom redirect URL where the users will go after the splash page.
        - useRedirectUrl (boolean): The Boolean indicating whether the the user will be redirected to the custom redirect URL after the splash page. A custom redirect URL must be set if this is true.
        - welcomeMessage (string): The welcome message for the users on the splash page.
        - language (string): The two-letter ISO 639-1 splash page language code. Uppercase and lowercase codes are accepted; responses use lowercase. Omitting this field preserves the current language. An unsupported code returns HTTP 400.
        - userConsent (object): User consent settings
        - themeId (string): The id of the selected splash theme.
        - splashLogo (object): The logo used in the splash page.
        - splashImage (object): The image used in the splash page.
        - splashPrepaidFront (object): The prepaid front image used in the splash page.
        - blockAllTrafficBeforeSignOn (boolean): How restricted allowing traffic should be. If true, all traffic types are blocked until the splash page is acknowledged. If false, all non-HTTP traffic is allowed before the splash page is acknowledged.
        - controllerDisconnectionBehavior (string): How login attempts should be handled when the controller is unreachable. Can be either 'open', 'restricted', or 'default'.
        - allowSimultaneousLogins (boolean): Whether or not to allow simultaneous logins from different devices.
        - guestSponsorship (object): Details associated with guest sponsored splash.
        - billing (object): Details associated with billing splash.
        - sentryEnrollment (object): Systems Manager sentry enrollment splash settings.
        - selfRegistration (object): Self-registration settings for splash with Meraki authentication.
        """

        kwargs.update(locals())

        if "splashTimeout" in kwargs:
            options = [30, 60, 120, 240, 480, 720, 1080, 1440, 2880, 5760, 7200, 10080, 20160, 43200, 86400, 129600]
            assert kwargs["splashTimeout"] in options, (
                f'''"splashTimeout" cannot be "{kwargs["splashTimeout"]}", & must be set to one of: {options}'''
            )
        if "language" in kwargs:
            options = [
                "DA",
                "DE",
                "EL",
                "EN",
                "ES",
                "FI",
                "FR",
                "GL",
                "IT",
                "JA",
                "KO",
                "NL",
                "NO",
                "PL",
                "PT",
                "RU",
                "SK",
                "SV",
                "UK",
                "ZH",
                "da",
                "de",
                "el",
                "en",
                "es",
                "fi",
                "fr",
                "gl",
                "it",
                "ja",
                "ko",
                "nl",
                "no",
                "pl",
                "pt",
                "ru",
                "sk",
                "sv",
                "uk",
                "zh",
            ]
            assert kwargs["language"] in options, (
                f'''"language" cannot be "{kwargs["language"]}", & must be set to one of: {options}'''
            )
        if "controllerDisconnectionBehavior" in kwargs:
            options = ["default", "open", "restricted"]
            assert kwargs["controllerDisconnectionBehavior"] in options, (
                f'''"controllerDisconnectionBehavior" cannot be "{kwargs["controllerDisconnectionBehavior"]}", & must be set to one of: {options}'''
            )

        networkId = urllib.parse.quote(networkId, safe="")
        number = urllib.parse.quote(number, safe="")
        resource = f"/networks/{networkId}/wireless/ssids/{number}/splash/settings"

        body_params = [
            "splashUrl",
            "useSplashUrl",
            "splashTimeout",
            "redirectUrl",
            "useRedirectUrl",
            "welcomeMessage",
            "language",
            "userConsent",
            "themeId",
            "splashLogo",
            "splashImage",
            "splashPrepaidFront",
            "blockAllTrafficBeforeSignOn",
            "controllerDisconnectionBehavior",
            "allowSimultaneousLogins",
            "guestSponsorship",
            "billing",
            "sentryEnrollment",
            "selfRegistration",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def updateNetworkWirelessSsidTimeouts(self, number: int, networkId: str, **kwargs):
        """
        **Update client timeout settings for an SSID. Omitted fields are left unchanged. Requires MR 33.2 or newer.**
        https://developer.cisco.com/meraki/api-v1/#!update-network-wireless-ssid-timeouts

        - number (integer): SSID number. Valid values are 0-14.
        - networkId (string): Network ID
        - idle (object): Client idle timeout configuration for this SSID.
        - session (object): Client session timeout configuration for this SSID.
        """

        kwargs.update(locals())

        number = urllib.parse.quote(number, safe="")
        networkId = urllib.parse.quote(networkId, safe="")
        resource = f"/networks/{networkId}/wireless/ssids/{number}/timeouts"

        body_params = [
            "idle",
            "session",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def updateNetworkWirelessSsidTrafficShapingRules(self, networkId: str, number: str, **kwargs):
        """
            **Update the traffic shaping rules for an SSID on an MR network.**
            https://developer.cisco.com/meraki/api-v1/#!update-network-wireless-ssid-traffic-shaping-rules

            - networkId (string): Network ID
            - number (string): Number
            - trafficShapingEnabled (boolean): Whether traffic shaping rules are applied to clients on your SSID.
            - defaultRulesEnabled (boolean): Whether default traffic shaping rules are enabled (true) or disabled (false). There are 4 default rules, which can be seen on your network's traffic shaping page. Note that default rules count against the rule limit of 8.
            - rules (array):     An array of traffic shaping rules. Rules are applied in the order that
        they are specified in. An empty list (or null) means no rules. Note that
        you are allowed a maximum of 8 rules.

        """

        kwargs.update(locals())

        networkId = urllib.parse.quote(networkId, safe="")
        number = urllib.parse.quote(number, safe="")
        resource = f"/networks/{networkId}/wireless/ssids/{number}/trafficShaping/rules"

        body_params = [
            "trafficShapingEnabled",
            "defaultRulesEnabled",
            "rules",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def updateNetworkWirelessSsidVpn(self, networkId: str, number: str, **kwargs):
        """
        **Update the VPN settings for the SSID**
        https://developer.cisco.com/meraki/api-v1/#!update-network-wireless-ssid-vpn

        - networkId (string): Network ID
        - number (string): Number
        - concentrator (object): The VPN concentrator settings for this SSID.
        - splitTunnel (object): The VPN split tunnel settings for this SSID.
        - failover (object): Secondary VPN concentrator settings. This is only used when two VPN concentrators are configured on the SSID.
        """

        kwargs.update(locals())

        networkId = urllib.parse.quote(networkId, safe="")
        number = urllib.parse.quote(number, safe="")
        resource = f"/networks/{networkId}/wireless/ssids/{number}/vpn"

        body_params = [
            "concentrator",
            "splitTunnel",
            "failover",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def updateNetworkWirelessZigbee(self, networkId: str, **kwargs):
        """
        **Update Zigbee Configs for specified network**
        https://developer.cisco.com/meraki/api-v1/#!update-network-wireless-zigbee

        - networkId (string): Network ID
        - enabled (boolean): To enable/disable Zigbee on the network
        - iotController (object): Zigbee's IoT controller details
        - lockManagement (object): Login Credentials of on-premises lock management
        - defaults (object): Default Settings for Zigbee Devices
        """

        kwargs.update(locals())

        networkId = urllib.parse.quote(networkId, safe="")
        resource = f"/networks/{networkId}/wireless/zigbee"

        body_params = [
            "enabled",
            "iotController",
            "lockManagement",
            "defaults",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def createOrganizationWirelessDevicesLiveToolsClientDisconnect(self, organizationId: str, clientId: str, **kwargs):
        """
                **Enqueue a job to disconnect a client from an AP. This tool supports Wireless APs and requires write access to the AP's network.
        This endpoint has a sustained rate limit of one request every five seconds per device, with an allowed burst of five requests. If you receive HTTP 429, wait for the Retry-After interval before retrying.
        Poll the returned URL or request a webhook callback for the finished job. Callbacks require organization admin access.**
                https://developer.cisco.com/meraki/api-v1/#!create-organization-wireless-devices-live-tools-client-disconnect

                - organizationId (string): Organization ID
                - clientId (string): Client ID
                - callback (object): Details for the callback. Please include either an httpServerId OR url and sharedSecret
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        clientId = urllib.parse.quote(clientId, safe="")
        resource = f"/organizations/{organizationId}/wireless/devices/liveTools/clients/{clientId}/disconnect"

        body_params = [
            "callback",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "disconnect",
            "body": payload,
        }
        return action

    def createOrganizationWirelessDevicesProvisioningDeployment(self, organizationId: str, items: list, **kwargs):
        """
        **Create a zero touch deployment for a wireless access point**
        https://developer.cisco.com/meraki/api-v1/#!create-organization-wireless-devices-provisioning-deployment

        - organizationId (string): Organization ID
        - items (array): List of zero touch deployments to create
        - meta (object): Metadata relevant to the paginated dataset
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/wireless/devices/provisioning/deployments"

        body_params = [
            "items",
            "meta",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def updateOrganizationWirelessDevicesProvisioningDeployments(self, organizationId: str, items: list, **kwargs):
        """
        **Update a zero touch deployment**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-wireless-devices-provisioning-deployments

        - organizationId (string): Organization ID
        - items (array): List of zero touch deployments to create
        - meta (object): Metadata relevant to the paginated dataset
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/wireless/devices/provisioning/deployments"

        body_params = [
            "items",
            "meta",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def deleteOrganizationWirelessDevicesProvisioningDeployment(self, organizationId: str, deploymentId: str):
        """
        **Delete a zero touch deployment**
        https://developer.cisco.com/meraki/api-v1/#!delete-organization-wireless-devices-provisioning-deployment

        - organizationId (string): Organization ID
        - deploymentId (string): Deployment ID
        """

        organizationId = urllib.parse.quote(organizationId, safe="")
        deploymentId = urllib.parse.quote(deploymentId, safe="")
        resource = f"/organizations/{organizationId}/wireless/devices/provisioning/deployments/{deploymentId}"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def createOrganizationWirelessLocationScanningReceiver(
        self, organizationId: str, network: dict, url: str, version: str, radio: dict, sharedSecret: str, **kwargs
    ):
        """
        **Add new receiver for scanning API**
        https://developer.cisco.com/meraki/api-v1/#!create-organization-wireless-location-scanning-receiver

        - organizationId (string): Organization ID
        - network (object): Add scanning API receiver for network
        - url (string): Receiver Url
        - version (string): Scanning API Version
        - radio (object): Add scanning API Radio
        - sharedSecret (string): Secret Value for Receiver
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/wireless/location/scanning/receivers"

        body_params = [
            "network",
            "url",
            "version",
            "radio",
            "sharedSecret",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def updateOrganizationWirelessLocationScanningReceiver(self, organizationId: str, receiverId: str, **kwargs):
        """
        **Change scanning API receiver settings**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-wireless-location-scanning-receiver

        - organizationId (string): Organization ID
        - receiverId (string): Receiver ID
        - url (string): Receiver Url
        - version (string): Scanning API Version
        - radio (object): Add scanning API Radio
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        receiverId = urllib.parse.quote(receiverId, safe="")
        resource = f"/organizations/{organizationId}/wireless/location/scanning/receivers/{receiverId}"

        body_params = [
            "url",
            "version",
            "radio",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def deleteOrganizationWirelessLocationScanningReceiver(self, organizationId: str, receiverId: str):
        """
        **Delete a scanning API receiver**
        https://developer.cisco.com/meraki/api-v1/#!delete-organization-wireless-location-scanning-receiver

        - organizationId (string): Organization ID
        - receiverId (string): Receiver ID
        """

        organizationId = urllib.parse.quote(organizationId, safe="")
        receiverId = urllib.parse.quote(receiverId, safe="")
        resource = f"/organizations/{organizationId}/wireless/location/scanning/receivers/{receiverId}"

        action = {
            "resource": resource,
            "operation": "delete",
        }
        return action

    def updateOrganizationWirelessMqttSettings(self, organizationId: str, network: dict, mqtt: dict, **kwargs):
        """
        **Add new broker config for wireless MQTT**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-wireless-mqtt-settings

        - organizationId (string): Organization ID
        - network (object): Add MQTT Settings for network
        - mqtt (object): MQTT Settings for network
        - ble (object): MQTT BLE Settings for network
        - wifi (object): MQTT Wi-Fi Settings for network
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/wireless/mqtt/settings"

        body_params = [
            "network",
            "mqtt",
            "ble",
            "wifi",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def recalculateOrganizationWirelessRadioAutoRfChannels(self, organizationId: str, networkIds: list, **kwargs):
        """
        **Recalculates automatically assigned channels for every AP within specified the specified network(s). Note: This could cause a brief loss in connectivity for wireless clients.**
        https://developer.cisco.com/meraki/api-v1/#!recalculate-organization-wireless-radio-auto-rf-channels

        - organizationId (string): Organization ID
        - networkIds (array): A list of network ids (limit: 15).
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/wireless/radio/autoRf/channels/recalculate"

        body_params = [
            "networkIds",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def createOrganizationWirelessSsidsFirewallIsolationAllowlistEntry(
        self, organizationId: str, client: dict, ssid: dict, network: dict, **kwargs
    ):
        """
        **Create isolation allow list MAC entry for this organization**
        https://developer.cisco.com/meraki/api-v1/#!create-organization-wireless-ssids-firewall-isolation-allowlist-entry

        - organizationId (string): Organization ID
        - client (object): The client of allowlist
        - ssid (object): The SSID that allowlist belongs to
        - network (object): The Network that allowlist belongs to
        - description (string): The description of mac address
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/wireless/ssids/firewall/isolation/allowlist/entries"

        body_params = [
            "description",
            "client",
            "ssid",
            "network",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def deleteOrganizationWirelessSsidsFirewallIsolationAllowlistEntry(self, organizationId: str, entryId: str):
        """
        **Destroy isolation allow list MAC entry for this organization**
        https://developer.cisco.com/meraki/api-v1/#!delete-organization-wireless-ssids-firewall-isolation-allowlist-entry

        - organizationId (string): Organization ID
        - entryId (string): Entry ID
        """

        organizationId = urllib.parse.quote(organizationId, safe="")
        entryId = urllib.parse.quote(entryId, safe="")
        resource = f"/organizations/{organizationId}/wireless/ssids/firewall/isolation/allowlist/entries/{entryId}"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def updateOrganizationWirelessSsidsFirewallIsolationAllowlistEntry(self, organizationId: str, entryId: str, **kwargs):
        """
        **Update isolation allow list MAC entry info**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-wireless-ssids-firewall-isolation-allowlist-entry

        - organizationId (string): Organization ID
        - entryId (string): Entry ID
        - description (string): The description of mac address
        - client (object): The client of allowlist
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        entryId = urllib.parse.quote(entryId, safe="")
        resource = f"/organizations/{organizationId}/wireless/ssids/firewall/isolation/allowlist/entries/{entryId}"

        body_params = [
            "description",
            "client",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def createOrganizationWirelessSsidsProfile(self, organizationId: str, name: str, ssid: dict, **kwargs):
        """
        **Create a new SSID profile in an organization**
        https://developer.cisco.com/meraki/api-v1/#!create-organization-wireless-ssids-profile

        - organizationId (string): Organization ID
        - name (string): Name of the SSID profile
        - ssid (object): SSID configuration for the profile
        - precedence (object): Precedence configuration for the SSID profile
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/wireless/ssids/profiles"

        body_params = [
            "name",
            "precedence",
            "ssid",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def createOrganizationWirelessSsidsProfilesAssignment(self, organizationId: str, profile: dict, ssid: dict, **kwargs):
        """
        **Assigns an SSID profile to an SSID in the organization**
        https://developer.cisco.com/meraki/api-v1/#!create-organization-wireless-ssids-profiles-assignment

        - organizationId (string): Organization ID
        - profile (object): SSID profile to assign
        - ssid (object): SSID to assign the SSID profile to
        - network (object): Network containing the SSID (required if SSID number is used)
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/wireless/ssids/profiles/assignments"

        body_params = [
            "profile",
            "ssid",
            "network",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def deleteOrganizationWirelessSsidsProfilesAssignments(self, organizationId: str, ssid: dict, **kwargs):
        """
        **Unassigns the SSID profile assigned to an SSID**
        https://developer.cisco.com/meraki/api-v1/#!delete-organization-wireless-ssids-profiles-assignments

        - organizationId (string): Organization ID
        - ssid (object): SSID to delete the SSID profile assignment of
        - network (object): Network containing the SSID (required if SSID number is used)
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/wireless/ssids/profiles/assignments"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def updateOrganizationWirelessSsidsProfile(self, organizationId: str, id: str, **kwargs):
        """
        **Update this SSID profile**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-wireless-ssids-profile

        - organizationId (string): Organization ID
        - id (string): ID
        - name (string): Name of the SSID profile
        - ssid (object): SSID configuration for the profile
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        id = urllib.parse.quote(id, safe="")
        resource = f"/organizations/{organizationId}/wireless/ssids/profiles/{id}"

        body_params = [
            "name",
            "ssid",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def deleteOrganizationWirelessSsidsProfile(self, organizationId: str, id: str):
        """
        **Delete an SSID profile**
        https://developer.cisco.com/meraki/api-v1/#!delete-organization-wireless-ssids-profile

        - organizationId (string): Organization ID
        - id (string): ID
        """

        organizationId = urllib.parse.quote(organizationId, safe="")
        id = urllib.parse.quote(id, safe="")
        resource = f"/organizations/{organizationId}/wireless/ssids/profiles/{id}"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def updateOrganizationWirelessZigbeeDevice(self, organizationId: str, id: str, enrolled: bool, **kwargs):
        """
        **Endpoint to update zigbee gateways**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-wireless-zigbee-device

        - organizationId (string): Organization ID
        - id (string): ID
        - enrolled (boolean): Parameter to enroll or unenroll the zigbee devices
        - channel (string): The new channel for the zigbee device
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        id = urllib.parse.quote(id, safe="")
        resource = f"/organizations/{organizationId}/wireless/zigbee/devices/{id}"

        body_params = [
            "enrolled",
            "channel",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def updateOrganizationWirelessZigbeeDoorLock(self, organizationId: str, doorLockId: str, **kwargs):
        """
        **Endpoint to batch update door locks params**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-wireless-zigbee-door-lock

        - organizationId (string): Organization ID
        - doorLockId (string): Door lock ID
        - name (string): Door lock name to update
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        doorLockId = urllib.parse.quote(doorLockId, safe="")
        resource = f"/organizations/{organizationId}/wireless/zigbee/doorLocks/{doorLockId}"

        body_params = [
            "name",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action
