import urllib


class ActionBatchOrganizations:
    def __init__(self):
        super().__init__()

    def updateOrganization(self, organizationId: str, **kwargs):
        """
        **Update an organization**
        https://developer.cisco.com/meraki/api-v1/#!update-organization

        - organizationId (string): Organization ID
        - name (string): The name of the organization
        - management (object): Information about the organization's management system
        - api (object): API-specific settings
        - privacy (object): Privacy-related settings for the organization.
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}"

        body_params = [
            "name",
            "management",
            "api",
            "privacy",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def createOrganizationAdaptivePolicyAcl(self, organizationId: str, name: str, rules: list, ipVersion: str, **kwargs):
        """
        **Creates new adaptive policy ACL**
        https://developer.cisco.com/meraki/api-v1/#!create-organization-adaptive-policy-acl

        - organizationId (string): Organization ID
        - name (string): Name of the adaptive policy ACL
        - rules (array): An ordered array of the adaptive policy ACL rules.
        - ipVersion (string): IP version of adpative policy ACL. One of: 'any', 'ipv4' or 'ipv6'
        - description (string): Description of the adaptive policy ACL
        """

        kwargs.update(locals())

        if "ipVersion" in kwargs:
            options = ["any", "ipv4", "ipv6"]
            assert kwargs["ipVersion"] in options, (
                f'''"ipVersion" cannot be "{kwargs["ipVersion"]}", & must be set to one of: {options}'''
            )

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/adaptivePolicy/acls"

        body_params = [
            "name",
            "description",
            "rules",
            "ipVersion",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def updateOrganizationAdaptivePolicyAcl(self, organizationId: str, aclId: str, **kwargs):
        """
        **Updates an adaptive policy ACL**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-adaptive-policy-acl

        - organizationId (string): Organization ID
        - aclId (string): Acl ID
        - name (string): Name of the adaptive policy ACL
        - description (string): Description of the adaptive policy ACL
        - rules (array): An ordered array of the adaptive policy ACL rules. An empty array will clear the rules.
        - ipVersion (string): IP version of adpative policy ACL. One of: 'any', 'ipv4' or 'ipv6'
        """

        kwargs.update(locals())

        if "ipVersion" in kwargs:
            options = ["any", "ipv4", "ipv6"]
            assert kwargs["ipVersion"] in options, (
                f'''"ipVersion" cannot be "{kwargs["ipVersion"]}", & must be set to one of: {options}'''
            )

        organizationId = urllib.parse.quote(organizationId, safe="")
        aclId = urllib.parse.quote(aclId, safe="")
        resource = f"/organizations/{organizationId}/adaptivePolicy/acls/{aclId}"

        body_params = [
            "name",
            "description",
            "rules",
            "ipVersion",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def deleteOrganizationAdaptivePolicyAcl(self, organizationId: str, aclId: str):
        """
        **Deletes the specified adaptive policy ACL. Note this adaptive policy ACL will also be removed from policies using it.**
        https://developer.cisco.com/meraki/api-v1/#!delete-organization-adaptive-policy-acl

        - organizationId (string): Organization ID
        - aclId (string): Acl ID
        """

        organizationId = urllib.parse.quote(organizationId, safe="")
        aclId = urllib.parse.quote(aclId, safe="")
        resource = f"/organizations/{organizationId}/adaptivePolicy/acls/{aclId}"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def createOrganizationAdaptivePolicyGroup(self, organizationId: str, name: str, sgt: int, **kwargs):
        """
        **Creates a new adaptive policy group**
        https://developer.cisco.com/meraki/api-v1/#!create-organization-adaptive-policy-group

        - organizationId (string): Organization ID
        - name (string): Name of the group
        - sgt (integer): SGT value of the group
        - description (string): Description of the group (default: "")
        - policyObjects (array): The policy objects that belong to this group; traffic from addresses specified by these policy objects will be tagged with this group's SGT value if no other tagging scheme is being used (each requires one unique attribute) (default: [])
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/adaptivePolicy/groups"

        body_params = [
            "name",
            "sgt",
            "description",
            "policyObjects",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def updateOrganizationAdaptivePolicyGroup(self, organizationId: str, id: str, **kwargs):
        """
        **Updates an adaptive policy group. If updating "Infrastructure", only the SGT is allowed. Cannot update "Unknown".**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-adaptive-policy-group

        - organizationId (string): Organization ID
        - id (string): ID
        - name (string): Name of the group
        - sgt (integer): SGT value of the group
        - description (string): Description of the group
        - policyObjects (array): The policy objects that belong to this group; traffic from addresses specified by these policy objects will be tagged with this group's SGT value if no other tagging scheme is being used (each requires one unique attribute)
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        id = urllib.parse.quote(id, safe="")
        resource = f"/organizations/{organizationId}/adaptivePolicy/groups/{id}"

        body_params = [
            "name",
            "sgt",
            "description",
            "policyObjects",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def deleteOrganizationAdaptivePolicyGroup(self, organizationId: str, id: str):
        """
        **Deletes the specified adaptive policy group and any associated policies and references**
        https://developer.cisco.com/meraki/api-v1/#!delete-organization-adaptive-policy-group

        - organizationId (string): Organization ID
        - id (string): ID
        """

        organizationId = urllib.parse.quote(organizationId, safe="")
        id = urllib.parse.quote(id, safe="")
        resource = f"/organizations/{organizationId}/adaptivePolicy/groups/{id}"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def createOrganizationAdaptivePolicyPolicy(self, organizationId: str, sourceGroup: dict, destinationGroup: dict, **kwargs):
        """
        **Add an Adaptive Policy**
        https://developer.cisco.com/meraki/api-v1/#!create-organization-adaptive-policy-policy

        - organizationId (string): Organization ID
        - sourceGroup (object): The source adaptive policy group (requires one unique attribute)
        - destinationGroup (object): The destination adaptive policy group (requires one unique attribute)
        - acls (array): An ordered array of adaptive policy ACLs (each requires one unique attribute) that apply to this policy (default: [])
        - lastEntryRule (string): The rule to apply if there is no matching ACL (default: "default")
        """

        kwargs.update(locals())

        if "lastEntryRule" in kwargs:
            options = ["allow", "default", "deny"]
            assert kwargs["lastEntryRule"] in options, (
                f'''"lastEntryRule" cannot be "{kwargs["lastEntryRule"]}", & must be set to one of: {options}'''
            )

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/adaptivePolicy/policies"

        body_params = [
            "sourceGroup",
            "destinationGroup",
            "acls",
            "lastEntryRule",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def updateOrganizationAdaptivePolicyPolicy(self, organizationId: str, id: str, **kwargs):
        """
        **Update an Adaptive Policy**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-adaptive-policy-policy

        - organizationId (string): Organization ID
        - id (string): ID
        - sourceGroup (object): The source adaptive policy group (requires one unique attribute)
        - destinationGroup (object): The destination adaptive policy group (requires one unique attribute)
        - acls (array): An ordered array of adaptive policy ACLs (each requires one unique attribute) that apply to this policy
        - lastEntryRule (string): The rule to apply if there is no matching ACL
        """

        kwargs.update(locals())

        if "lastEntryRule" in kwargs:
            options = ["allow", "default", "deny"]
            assert kwargs["lastEntryRule"] in options, (
                f'''"lastEntryRule" cannot be "{kwargs["lastEntryRule"]}", & must be set to one of: {options}'''
            )

        organizationId = urllib.parse.quote(organizationId, safe="")
        id = urllib.parse.quote(id, safe="")
        resource = f"/organizations/{organizationId}/adaptivePolicy/policies/{id}"

        body_params = [
            "sourceGroup",
            "destinationGroup",
            "acls",
            "lastEntryRule",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def deleteOrganizationAdaptivePolicyPolicy(self, organizationId: str, id: str):
        """
        **Delete an Adaptive Policy**
        https://developer.cisco.com/meraki/api-v1/#!delete-organization-adaptive-policy-policy

        - organizationId (string): Organization ID
        - id (string): ID
        """

        organizationId = urllib.parse.quote(organizationId, safe="")
        id = urllib.parse.quote(id, safe="")
        resource = f"/organizations/{organizationId}/adaptivePolicy/policies/{id}"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def updateOrganizationAdaptivePolicySettings(self, organizationId: str, **kwargs):
        """
        **Update global adaptive policy settings**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-adaptive-policy-settings

        - organizationId (string): Organization ID
        - enabledNetworks (array): List of network IDs with adaptive policy enabled
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/adaptivePolicy/settings"

        body_params = [
            "enabledNetworks",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def createOrganizationAlertsProfile(
        self, organizationId: str, type: str, alertCondition: dict, recipients: dict, networkTags: list, **kwargs
    ):
        """
        **Create an organization-wide alert configuration**
        https://developer.cisco.com/meraki/api-v1/#!create-organization-alerts-profile

        - organizationId (string): Organization ID
        - type (string): The alert type
        - alertCondition (object): The conditions that determine if the alert triggers
        - recipients (object): List of recipients that will recieve the alert.
        - networkTags (array): Networks with these tags will be monitored for the alert
        - description (string): User supplied description of the alert
        """

        kwargs.update(locals())

        if "type" in kwargs:
            options = [
                "appOutage",
                "voipJitter",
                "voipMos",
                "voipPacketLoss",
                "wanLatency",
                "wanPacketLoss",
                "wanStatus",
                "wanUtilization",
            ]
            assert kwargs["type"] in options, f'''"type" cannot be "{kwargs["type"]}", & must be set to one of: {options}'''

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/alerts/profiles"

        body_params = [
            "type",
            "alertCondition",
            "recipients",
            "networkTags",
            "description",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def updateOrganizationAlertsProfile(self, organizationId: str, alertConfigId: str, **kwargs):
        """
        **Update an organization-wide alert config**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-alerts-profile

        - organizationId (string): Organization ID
        - alertConfigId (string): Alert config ID
        - enabled (boolean): Is the alert config enabled
        - type (string): The alert type
        - alertCondition (object): The conditions that determine if the alert triggers
        - recipients (object): List of recipients that will recieve the alert.
        - networkTags (array): Networks with these tags will be monitored for the alert
        - description (string): User supplied description of the alert
        """

        kwargs.update(locals())

        if "type" in kwargs:
            options = [
                "appOutage",
                "voipJitter",
                "voipMos",
                "voipPacketLoss",
                "wanLatency",
                "wanPacketLoss",
                "wanStatus",
                "wanUtilization",
            ]
            assert kwargs["type"] in options, f'''"type" cannot be "{kwargs["type"]}", & must be set to one of: {options}'''

        organizationId = urllib.parse.quote(organizationId, safe="")
        alertConfigId = urllib.parse.quote(alertConfigId, safe="")
        resource = f"/organizations/{organizationId}/alerts/profiles/{alertConfigId}"

        body_params = [
            "enabled",
            "type",
            "alertCondition",
            "recipients",
            "networkTags",
            "description",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def deleteOrganizationAlertsProfile(self, organizationId: str, alertConfigId: str):
        """
        **Removes an organization-wide alert config**
        https://developer.cisco.com/meraki/api-v1/#!delete-organization-alerts-profile

        - organizationId (string): Organization ID
        - alertConfigId (string): Alert config ID
        """

        organizationId = urllib.parse.quote(organizationId, safe="")
        alertConfigId = urllib.parse.quote(alertConfigId, safe="")
        resource = f"/organizations/{organizationId}/alerts/profiles/{alertConfigId}"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def createOrganizationApiPushProfile(self, organizationId: str, iname: str, topic: dict, receiver: dict, **kwargs):
        """
        **Create a Push API profile to subscribe to a topic and send its messages to a receiver profile.**
        https://developer.cisco.com/meraki/api-v1/#!create-organization-api-push-profile

        - organizationId (string): Organization ID
        - iname (string): Immutable name of the resource. Must be unique within resources of this type.
        - topic (object): Push topic
        - receiver (object): Push receiver profile
        - name (string): Name of push profile
        - description (string): Description of push profile
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/api/push/profiles"

        body_params = [
            "iname",
            "name",
            "description",
            "topic",
            "receiver",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def updateOrganizationApiPushProfile(self, organizationId: str, iname: str, **kwargs):
        """
        **Update a Push API profile's name, description, topic, receiver profile or other configuration.**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-api-push-profile

        - organizationId (string): Organization ID
        - iname (string): Iname
        - name (string): Name of push profile
        - description (string): Description of push profile
        - topic (object): Push topic
        - receiver (object): Push receiver profile
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        iname = urllib.parse.quote(iname, safe="")
        resource = f"/organizations/{organizationId}/api/push/profiles/{iname}"

        body_params = [
            "name",
            "description",
            "topic",
            "receiver",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def deleteOrganizationApiPushProfile(self, organizationId: str, iname: str):
        """
        **Delete a Push API profile to unsubscribe from a topic, ending that topic's message delivery to a receiver profile.**
        https://developer.cisco.com/meraki/api-v1/#!delete-organization-api-push-profile

        - organizationId (string): Organization ID
        - iname (string): Iname
        """

        organizationId = urllib.parse.quote(organizationId, safe="")
        iname = urllib.parse.quote(iname, safe="")
        resource = f"/organizations/{organizationId}/api/push/profiles/{iname}"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def createOrganizationApiPushReceiversProfile(self, organizationId: str, iname: str, receiver: dict, **kwargs):
        """
        **Create a Push API receiver profile to define an external receiver for Push API messages. You may re-use an existing organization-wide webhook receiver.**
        https://developer.cisco.com/meraki/api-v1/#!create-organization-api-push-receivers-profile

        - organizationId (string): Organization ID
        - iname (string): Immutable name of the resource. Must be unique within resources of this type.
        - receiver (object): Webhook receiver
        - name (string): Name of receiver profile
        - description (string): Description of receiver profile
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/api/push/receivers/profiles"

        body_params = [
            "iname",
            "name",
            "description",
            "receiver",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def deleteOrganizationApiPushReceiversProfile(self, organizationId: str, iname: str):
        """
        **Delete a Push API receiver profile.**
        https://developer.cisco.com/meraki/api-v1/#!delete-organization-api-push-receivers-profile

        - organizationId (string): Organization ID
        - iname (string): Iname
        """

        organizationId = urllib.parse.quote(organizationId, safe="")
        iname = urllib.parse.quote(iname, safe="")
        resource = f"/organizations/{organizationId}/api/push/receivers/profiles/{iname}"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def updateOrganizationApiPushReceiversProfile(self, organizationId: str, iname: str, **kwargs):
        """
        **Update a Push API receiver profile's name, description, or receiver configuration.**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-api-push-receivers-profile

        - organizationId (string): Organization ID
        - iname (string): Iname
        - name (string): Name of the receiver profile
        - description (string): Description of the receiver profile
        - receiver (object): API Push Receiver details
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        iname = urllib.parse.quote(iname, safe="")
        resource = f"/organizations/{organizationId}/api/push/receivers/profiles/{iname}"

        body_params = [
            "name",
            "description",
            "receiver",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def createOrganizationAssuranceAlertsProfile(
        self, organizationId: str, name: str, networkIds: list, alertTypes: list, configuration: dict, **kwargs
    ):
        """
        **Create an alert profile**
        https://developer.cisco.com/meraki/api-v1/#!create-organization-assurance-alerts-profile

        - organizationId (string): Organization ID
        - name (string): Name of the alert profile
        - networkIds (array): Networks associated with this alert profile
        - alertTypes (array): Alert types associated with this alert profile
        - configuration (object): Alert configuration for this profile
        - alertScheduleId (string): ID of the alert schedule associated with this profile
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/assurance/alerts/profiles"

        body_params = [
            "name",
            "networkIds",
            "alertTypes",
            "alertScheduleId",
            "configuration",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def updateOrganizationAssuranceAlertsProfile(
        self, organizationId: str, profileId: str, name: str, networkIds: list, alertTypes: list, configuration: dict, **kwargs
    ):
        """
        **Update an alert profile**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-assurance-alerts-profile

        - organizationId (string): Organization ID
        - profileId (string): Profile ID
        - name (string): Name of the alert profile
        - networkIds (array): Networks associated with this alert profile
        - alertTypes (array): Alert types associated with this alert profile
        - configuration (object): Alert configuration for this profile
        - alertScheduleId (string): ID of the alert schedule associated with this profile
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        profileId = urllib.parse.quote(profileId, safe="")
        resource = f"/organizations/{organizationId}/assurance/alerts/profiles/{profileId}"

        body_params = [
            "name",
            "networkIds",
            "alertTypes",
            "alertScheduleId",
            "configuration",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def deleteOrganizationAssuranceAlertsProfile(self, organizationId: str, profileId: str):
        """
        **Delete an alert profile for this organization**
        https://developer.cisco.com/meraki/api-v1/#!delete-organization-assurance-alerts-profile

        - organizationId (string): Organization ID
        - profileId (string): Profile ID
        """

        organizationId = urllib.parse.quote(organizationId, safe="")
        profileId = urllib.parse.quote(profileId, safe="")
        resource = f"/organizations/{organizationId}/assurance/alerts/profiles/{profileId}"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def createOrganizationAuthRadiusServer(self, organizationId: str, address: str, secret: str, **kwargs):
        """
        **Add an organization-wide RADIUS server**
        https://developer.cisco.com/meraki/api-v1/#!create-organization-auth-radius-server

        - organizationId (string): Organization ID
        - address (string): The IP address or FQDN of the RADIUS server
        - secret (string): Shared secret of the RADIUS server
        - name (string): The name of the RADIUS server
        - modes (array): Available server modes
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/auth/radius/servers"

        body_params = [
            "name",
            "address",
            "modes",
            "secret",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def updateOrganizationAuthRadiusServer(self, organizationId: str, serverId: str, **kwargs):
        """
        **Update an organization-wide RADIUS server**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-auth-radius-server

        - organizationId (string): Organization ID
        - serverId (string): Server ID
        - name (string): The name of the RADIUS server
        - address (string): The IP address or FQDN of the RADIUS server
        - modes (array): Available server modes
        - secret (string): Shared secret of the RADIUS server
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        serverId = urllib.parse.quote(serverId, safe="")
        resource = f"/organizations/{organizationId}/auth/radius/servers/{serverId}"

        body_params = [
            "name",
            "address",
            "modes",
            "secret",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def deleteOrganizationAuthRadiusServer(self, organizationId: str, serverId: str):
        """
        **Delete an organization-wide RADIUS server from a organization**
        https://developer.cisco.com/meraki/api-v1/#!delete-organization-auth-radius-server

        - organizationId (string): Organization ID
        - serverId (string): Server ID
        """

        organizationId = urllib.parse.quote(organizationId, safe="")
        serverId = urllib.parse.quote(serverId, safe="")
        resource = f"/organizations/{organizationId}/auth/radius/servers/{serverId}"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def createOrganizationBrandingPolicy(self, organizationId: str, name: str, **kwargs):
        """
               **Add a new branding policy to an organization**
               https://developer.cisco.com/meraki/api-v1/#!create-organization-branding-policy

               - organizationId (string): Organization ID
               - name (string): Name of the Dashboard branding policy.
               - enabled (boolean): Boolean indicating whether this policy is enabled.
               - appearance (object): Dashboard appearance settings.
               - adminSettings (object): Settings for describing which kinds of admins this policy applies to.
               - helpSettings (object):       Settings for describing the modifications to various Help page features. Each property in this object accepts one of
             'default or inherit' (do not modify functionality), 'hide' (remove the section from Dashboard), or 'show' (always show
             the section on Dashboard). Some properties in this object also accept custom HTML used to replace the section on
             Dashboard; see the documentation for each property to see the allowed values.
        Each property defaults to 'default or inherit' when not provided.
               - customLogo (object): Properties describing the custom logo attached to the branding policy.
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/brandingPolicies"

        body_params = [
            "name",
            "enabled",
            "appearance",
            "adminSettings",
            "helpSettings",
            "customLogo",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def updateOrganizationBrandingPoliciesPriorities(self, organizationId: str, **kwargs):
        """
        **Update the priority ordering of an organization's branding policies.**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-branding-policies-priorities

        - organizationId (string): Organization ID
        - brandingPolicyIds (array):       An ordered list of branding policy IDs that determines the priority order of how to apply the policies

        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/brandingPolicies/priorities"

        body_params = [
            "brandingPolicyIds",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def updateOrganizationBrandingPolicy(self, organizationId: str, brandingPolicyId: str, name: str, **kwargs):
        """
          **Update a branding policy**
          https://developer.cisco.com/meraki/api-v1/#!update-organization-branding-policy

          - organizationId (string): Organization ID
          - brandingPolicyId (string): Branding policy ID
          - name (string): Name of the Dashboard branding policy.
          - enabled (boolean): Boolean indicating whether this policy is enabled.
          - appearance (object): Dashboard appearance settings.
          - adminSettings (object): Settings for describing which kinds of admins this policy applies to.
          - helpSettings (object):       Settings for describing the modifications to various Help page features. Each property in this object accepts one of
        'default or inherit' (do not modify functionality), 'hide' (remove the section from Dashboard), or 'show' (always show
        the section on Dashboard). Some properties in this object also accept custom HTML used to replace the section on
        Dashboard; see the documentation for each property to see the allowed values.

          - customLogo (object): Properties describing the custom logo attached to the branding policy.
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        brandingPolicyId = urllib.parse.quote(brandingPolicyId, safe="")
        resource = f"/organizations/{organizationId}/brandingPolicies/{brandingPolicyId}"

        body_params = [
            "name",
            "enabled",
            "appearance",
            "adminSettings",
            "helpSettings",
            "customLogo",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def deleteOrganizationBrandingPolicy(self, organizationId: str, brandingPolicyId: str):
        """
        **Delete a branding policy**
        https://developer.cisco.com/meraki/api-v1/#!delete-organization-branding-policy

        - organizationId (string): Organization ID
        - brandingPolicyId (string): Branding policy ID
        """

        organizationId = urllib.parse.quote(organizationId, safe="")
        brandingPolicyId = urllib.parse.quote(brandingPolicyId, safe="")
        resource = f"/organizations/{organizationId}/brandingPolicies/{brandingPolicyId}"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def createOrganizationCertificatesAuthority(self, organizationId: str, featureType: str, **kwargs):
        """
        **Create a certificate authority for an organization. The response includes job information for tracking progress.**
        https://developer.cisco.com/meraki/api-v1/#!create-organization-certificates-authority

        - organizationId (string): Organization ID
        - featureType (string): Feature this CA serves (e.g., radsec, openroaming, zigbee)
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/certificates/authorities"

        body_params = [
            "featureType",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def updateOrganizationCertificatesAuthorities(self, organizationId: str, authorityId: str, **kwargs):
        """
        **Trust a newly created certificate authority (transition from untrusted to trusted).**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-certificates-authorities

        - organizationId (string): Organization ID
        - authorityId (string): ID of the certificate authority to trust. The CA must currently be untrusted.
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/certificates/authorities"

        body_params = [
            "authorityId",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def deleteOrganizationCertificatesAuthorities(self, organizationId: str, authorityId: str, name: str):
        """
        **Delete a certificate authority. The feature CA must be untrusted or revoked. Deletion takes effect immediately and the response confirms the deleted authority.**
        https://developer.cisco.com/meraki/api-v1/#!delete-organization-certificates-authorities

        - organizationId (string): Organization ID
        - authorityId (string): ID of the certificate authority to delete
        - name (string): Certificate authority name
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/certificates/authorities"

        action = {
            "resource": resource,
            "operation": "delete",
        }
        return action

    def revokeOrganizationCertificatesAuthorities(self, organizationId: str, authorityId: str, **kwargs):
        """
        **Revoke a trusted feature certificate authority.**
        https://developer.cisco.com/meraki/api-v1/#!revoke-organization-certificates-authorities

        - organizationId (string): Organization ID
        - authorityId (string): ID of the feature certificate authority to revoke
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/certificates/authorities/revoke"

        body_params = [
            "authorityId",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "revoke",
            "body": payload,
        }
        return action

    def importOrganizationCertificates(self, organizationId: str, managedBy: str, contents: str, description: str, **kwargs):
        """
        **Import certificate for this organization**
        https://developer.cisco.com/meraki/api-v1/#!import-organization-certificates

        - organizationId (string): Organization ID
        - managedBy (string): Certificate managed by type [system_manager, mr, encrypted_syslog, grpc_dial_out]
        - contents (string): Certificate content in valid PEM format
        - description (string): Certificate description
        """

        kwargs = locals()

        if "managedBy" in kwargs:
            options = ["encrypted_syslog", "grpc_dial_out", "mr", "system_manager"]
            assert kwargs["managedBy"] in options, (
                f'''"managedBy" cannot be "{kwargs["managedBy"]}", & must be set to one of: {options}'''
            )

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/certificates/import"

        body_params = [
            "managedBy",
            "contents",
            "description",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def createOrganizationComputeApplicationDeploymentsBulkCreate(
        self, organizationId: str, hosts: list, application: dict, enabled: bool, **kwargs
    ):
        """
        **Add Application Deployment agents for a list of hosts. Only valid for hosts with access to Meraki Insight.**
        https://developer.cisco.com/meraki/api-v1/#!create-organization-compute-application-deployments-bulk-create

        - organizationId (string): Organization ID
        - hosts (array): List of hosts to deploy applications on
        - application (object): Application information
        - enabled (boolean): Whether the deployment should be enabled
        - applicationConfiguration (object): Optional: Generic object for application-specific configuration
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/compute/application/deployments/bulkCreate"

        body_params = [
            "hosts",
            "application",
            "enabled",
            "applicationConfiguration",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "action",
            "body": payload,
        }
        return action

    def updateOrganizationComputeApplicationDeployment(self, organizationId: str, deploymentId: str, enabled: bool, **kwargs):
        """
        **Update a Deployment agent configuration. Only valid for hosts with access to Meraki Insight.**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-compute-application-deployment

        - organizationId (string): Organization ID
        - deploymentId (string): Deployment ID
        - enabled (boolean): Whether or not the Application Deployment agent is enabled for the host.
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        deploymentId = urllib.parse.quote(deploymentId, safe="")
        resource = f"/organizations/{organizationId}/compute/application/deployments/{deploymentId}"

        body_params = [
            "enabled",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "action",
            "body": payload,
        }
        return action

    def deleteOrganizationComputeApplicationDeployment(self, organizationId: str, deploymentId: str):
        """
        **Delete a Application Deployment agent from the host. Only valid for host with access to Meraki Insight.**
        https://developer.cisco.com/meraki/api-v1/#!delete-organization-compute-application-deployment

        - organizationId (string): Organization ID
        - deploymentId (string): Deployment ID
        """

        organizationId = urllib.parse.quote(organizationId, safe="")
        deploymentId = urllib.parse.quote(deploymentId, safe="")
        resource = f"/organizations/{organizationId}/compute/application/deployments/{deploymentId}"

        action = {
            "resource": resource,
            "operation": "action",
        }
        return action

    def createOrganizationConfigTemplate(self, organizationId: str, name: str, **kwargs):
        """
        **Create a new configuration template**
        https://developer.cisco.com/meraki/api-v1/#!create-organization-config-template

        - organizationId (string): Organization ID
        - name (string): The name of the configuration template
        - timeZone (string): The timezone of the configuration template. For a list of allowed timezones, please see the 'TZ' column in the table in <a target='_blank' href='https://en.wikipedia.org/wiki/List_of_tz_database_time_zones'>this article</a>. Not applicable if copying from existing network or template
        - copyFromNetworkId (string): The ID of the network or config template to copy configuration from
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/configTemplates"

        body_params = [
            "name",
            "timeZone",
            "copyFromNetworkId",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def updateOrganizationConfigTemplate(self, organizationId: str, configTemplateId: str, **kwargs):
        """
        **Update a configuration template**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-config-template

        - organizationId (string): Organization ID
        - configTemplateId (string): Config template ID
        - name (string): The name of the configuration template
        - timeZone (string): The timezone of the configuration template. For a list of allowed timezones, please see the 'TZ' column in the table in <a target='_blank' href='https://en.wikipedia.org/wiki/List_of_tz_database_time_zones'>this article.</a>
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        configTemplateId = urllib.parse.quote(configTemplateId, safe="")
        resource = f"/organizations/{organizationId}/configTemplates/{configTemplateId}"

        body_params = [
            "name",
            "timeZone",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def createOrganizationDevicesCellularDataProfile(
        self, organizationId: str, name: str, description: str, rules: list, **kwargs
    ):
        """
        **Add a cellular data management profile to this organization. Creates a cellular data management profile in this organization and returns the created profile, including its rules and actions.**
        https://developer.cisco.com/meraki/api-v1/#!create-organization-devices-cellular-data-profile

        - organizationId (string): Organization ID
        - name (string): Name of the profile to be added. This must be unique.
        - description (string): Description of the profile to be added.
        - rules (array): The rules associated with this profile. At least one rule and no more than two rules may be defined for a profile.
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/devices/cellular/data/profiles"

        body_params = [
            "name",
            "description",
            "rules",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def batchOrganizationDevicesCellularDataProfilesAssignmentsCreate(self, organizationId: str, items: list, **kwargs):
        """
        **Assign devices to a Cellular Data Management Profile in batch. Creates up to 100 device-to-profile assignments and returns the created assignment IDs.**
        https://developer.cisco.com/meraki/api-v1/#!batch-organization-devices-cellular-data-profiles-assignments-create

        - organizationId (string): Organization ID
        - items (array): List of device-to-profile assignments to create.
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/devices/cellular/data/profiles/assignments/batchCreate"

        body_params = [
            "items",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def bulkOrganizationDevicesCellularDataProfilesAssignmentsDelete(self, organizationId: str, items: list, **kwargs):
        """
        **Unassign devices from a Cellular Data Management Profile in batch. Removes up to 100 device-to-profile assignments and returns no response body on success.**
        https://developer.cisco.com/meraki/api-v1/#!bulk-organization-devices-cellular-data-profiles-assignments-delete

        - organizationId (string): Organization ID
        - items (array): List of device-to-profile assignments to remove.
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/devices/cellular/data/profiles/assignments/bulkDelete"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def updateOrganizationDevicesCellularDataProfile(self, organizationId: str, rules: list, profileId: str, **kwargs):
        """
        **Update a Cellular Data Management Profile. Note that changes made to this endpoint will overwrite existing settings for the profile so the entire profile, rules and actions should be sent when making an update.**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-devices-cellular-data-profile

        - organizationId (string): Organization ID
        - rules (array): The rules associated with this profile. At least one rule and no more than two rules may be defined for a profile.
        - profileId (string): ID of the profile.
        - description (string): New description of the profile.
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        profileId = urllib.parse.quote(profileId, safe="")
        resource = f"/organizations/{organizationId}/devices/cellular/data/profiles/{profileId}"

        body_params = [
            "profileId",
            "description",
            "rules",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def deleteOrganizationDevicesCellularDataProfile(self, organizationId: str, profileId: str):
        """
        **Delete a cellular data management profile from this organization. Removes the profile, including its associated rules and node assignments, and notifies affected devices of the resulting configuration change.**
        https://developer.cisco.com/meraki/api-v1/#!delete-organization-devices-cellular-data-profile

        - organizationId (string): Organization ID
        - profileId (string): Profile ID
        """

        organizationId = urllib.parse.quote(organizationId, safe="")
        profileId = urllib.parse.quote(profileId, safe="")
        resource = f"/organizations/{organizationId}/devices/cellular/data/profiles/{profileId}"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def createOrganizationDevicesCliProfile(self, organizationId: str, name: str, **kwargs):
        """
        **Create a CLI profile**
        https://developer.cisco.com/meraki/api-v1/#!create-organization-devices-cli-profile

        - organizationId (string): Organization ID
        - name (string): The name of the CLI profile
        - cliTemplate (string): CLI template
        - removalCliTemplate (string): CLI template used to remove the profile configuration
        - description (string): The description of the CLI profile
        - scheduledAt (string): Date time to deploy the profile at, or null for immediate deployment
        - variables (array): CLI profile template variables. Maximum 100 variables per profile. Each variable supports up to 3 validation rules.
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/devices/cli/profiles"

        body_params = [
            "name",
            "cliTemplate",
            "removalCliTemplate",
            "description",
            "scheduledAt",
            "variables",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "profiles/actions/create",
            "body": payload,
        }
        return action

    def createOrganizationDevicesCliProfilesNetworksAssignmentsBatchCreate(self, organizationId: str, items: list, **kwargs):
        """
        **Assign networks to CLI profiles in an organization in batch. Each CLI profile can use one device tag across all assigned networks.**
        https://developer.cisco.com/meraki/api-v1/#!create-organization-devices-cli-profiles-networks-assignments-batch-create

        - organizationId (string): Organization ID
        - items (array): List containing the network ID, device tag and Profile ID
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/devices/cli/profiles/networks/assignments/batchCreate"

        body_params = [
            "items",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "batch_create",
            "body": payload,
        }
        return action

    def createOrganizationDevicesCliProfilesNetworksAssignmentsBulkDelete(self, organizationId: str, items: list, **kwargs):
        """
        **Unassign networks from CLI profiles in an organization in batch.**
        https://developer.cisco.com/meraki/api-v1/#!create-organization-devices-cli-profiles-networks-assignments-bulk-delete

        - organizationId (string): Organization ID
        - items (array): List containing the network ID, device tag and Profile ID
        - force (boolean): Discard failed assignments without removing device configuration. Requires all removal jobs to have stopped.
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/devices/cli/profiles/networks/assignments/bulkDelete"

        body_params = [
            "items",
            "force",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "bulk_delete",
            "body": payload,
        }
        return action

    def batchOrganizationDevicesCliProfilesVariablesAssign(self, organizationId: str, items: list, **kwargs):
        """
                **Synchronously assign or clear CLI profile variable values for devices in an organization. Identify each assignment by profile ID and device serial. Only submitted variables are updated; omitted variables remain unchanged. The request is atomic: validation errors reject the entire request without saving values. Identical duplicate assignments to the same variable are combined; conflicting values reject the request. Responses include all variables from the active profile version. Read-only response metadata is ignored in requests. Repeating the same assignment preserves stored values when the target devices remain unchanged.

        For switch stacks, any current member serial identifies the stack. Submitted variables are saved to every current member. At least one member must match the profile's assignment tags. Membership is determined when the request is processed. Omitted variables can retain existing differences between members.**
                https://developer.cisco.com/meraki/api-v1/#!batch-organization-devices-cli-profiles-variables-assign

                - organizationId (string): Organization ID
                - items (array): Variable assignment operations to apply. Maximum 100 items.
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/devices/cli/profiles/variables/batchAssign"

        body_params = [
            "items",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "batch_assign",
            "body": payload,
        }
        return action

    def updateOrganizationDevicesCliProfilesVersion(self, organizationId: str, versionId: str, **kwargs):
        """
        **Favorite or unfavorite a published CLI profile version. This operation does not modify the version content or publication timestamp.**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-devices-cli-profiles-version

        - organizationId (string): Organization ID
        - versionId (string): Version ID
        - favorite (object): Favorite state for the CLI profile version
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        versionId = urllib.parse.quote(versionId, safe="")
        resource = f"/organizations/{organizationId}/devices/cli/profiles/versions/{versionId}"

        body_params = [
            "favorite",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def updateOrganizationDevicesCliProfile(self, organizationId: str, cliProfileId: str, name: str, **kwargs):
        """
        **Update a CLI profile**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-devices-cli-profile

        - organizationId (string): Organization ID
        - cliProfileId (string): Cli profile ID
        - name (string): The name of the CLI profile
        - description (string): The description of the CLI profile
        - cliTemplate (string): CLI template
        - removalCliTemplate (string): CLI template used to remove the profile configuration
        - scheduledAt (string): Date time to deploy the profile at, or null for immediate deployment
        - variables (array): CLI profile template variables. Maximum 100 variables per profile. Each variable supports up to 3 validation rules.
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        cliProfileId = urllib.parse.quote(cliProfileId, safe="")
        resource = f"/organizations/{organizationId}/devices/cli/profiles/{cliProfileId}"

        body_params = [
            "name",
            "description",
            "cliTemplate",
            "removalCliTemplate",
            "scheduledAt",
            "variables",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "profiles/actions/update",
            "body": payload,
        }
        return action

    def deleteOrganizationDevicesCliProfile(self, organizationId: str, cliProfileId: str, **kwargs):
        """
        **Delete a CLI profile. If the profile has assignments, this operation starts asynchronous removal of its device configuration. The profile is deleted automatically after all removals succeed.**
        https://developer.cisco.com/meraki/api-v1/#!delete-organization-devices-cli-profile

        - organizationId (string): Organization ID
        - cliProfileId (string): Cli profile ID
        - force (boolean): If true, delete the profile even when its device configuration could not be removed. Residual device configuration must be removed manually.
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        cliProfileId = urllib.parse.quote(cliProfileId, safe="")
        resource = f"/organizations/{organizationId}/devices/cli/profiles/{cliProfileId}"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def analyzeOrganizationDevicesConfigsAnalysis(self, organizationId: str, commands: dict, **kwargs):
        """
        **Create a job to analyze a Catalyst switch configuration. Submit up to 2,097,152 UTF-8 bytes of CLI text. Use the returned job ID to poll for the result.**
        https://developer.cisco.com/meraki/api-v1/#!analyze-organization-devices-configs-analysis

        - organizationId (string): Organization ID
        - commands (object): CLI configuration to analyze (maximum size 2,097,152 UTF-8 bytes). Supply commands.text and preserve line breaks and indentation.
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/devices/configs/analysis/analyze"

        body_params = [
            "commands",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "analyze",
            "body": payload,
        }
        return action

    def createOrganizationDevicesControllerMigration(self, organizationId: str, serials: list, target: str, **kwargs):
        """
        **Migrate devices to another controller or management mode**
        https://developer.cisco.com/meraki/api-v1/#!create-organization-devices-controller-migration

        - organizationId (string): Organization ID
        - serials (array): A list of Meraki Serials to migrate
        - target (string): The controller or management mode to which the devices will be migrated
        """

        kwargs = locals()

        if "target" in kwargs:
            options = ["wirelessController"]
            assert kwargs["target"] in options, (
                f'''"target" cannot be "{kwargs["target"]}", & must be set to one of: {options}'''
            )

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/devices/controller/migrations"

        body_params = [
            "serials",
            "target",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "mr/actions/migrate",
            "body": payload,
        }
        return action

    def bulkUpdateOrganizationDevicesDetails(self, organizationId: str, serials: list, details: list, **kwargs):
        """
        **Updating device details (currently only used for Catalyst devices)**
        https://developer.cisco.com/meraki/api-v1/#!bulk-update-organization-devices-details

        - organizationId (string): Organization ID
        - serials (array): A list of serials of devices to update
        - details (array): An array of details
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/devices/details/bulkUpdate"

        body_params = [
            "serials",
            "details",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "details/update",
            "body": payload,
        }
        return action

    def bulkOrganizationDevicesPacketCaptureCapturesDelete(self, organizationId: str, captureIds: list, **kwargs):
        """
        **BulkDelete packet captures from cloud**
        https://developer.cisco.com/meraki/api-v1/#!bulk-organization-devices-packet-capture-captures-delete

        - organizationId (string): Organization ID
        - captureIds (array): Delete the packet captures of the specified capture ids
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/devices/packetCapture/captures/bulkDelete"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def deleteOrganizationDevicesPacketCaptureCapture(self, organizationId: str, captureId: str):
        """
        **Delete a single packet capture from cloud using captureId**
        https://developer.cisco.com/meraki/api-v1/#!delete-organization-devices-packet-capture-capture

        - organizationId (string): Organization ID
        - captureId (string): Capture ID
        """

        organizationId = urllib.parse.quote(organizationId, safe="")
        captureId = urllib.parse.quote(captureId, safe="")
        resource = f"/organizations/{organizationId}/devices/packetCapture/captures/{captureId}"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def createOrganizationDevicesPacketCaptureSchedule(self, organizationId: str, devices: list, **kwargs):
        """
        **Create a schedule for packet capture. Eligible device families are switches, wireless access points, and Catalyst routers. All devices must belong to the same network. Campus Gateways are excluded.**
        https://developer.cisco.com/meraki/api-v1/#!create-organization-devices-packet-capture-schedule

        - organizationId (string): Organization ID
        - devices (array): device details
        - name (string): Name of the packet capture file
        - notes (string): Reason for capture
        - duration (integer): Duration of the capture in seconds
        - filterExpression (string): Filter expression for the capture
        - enabled (boolean): Enable or disable the schedule
        - schedule (object): Schedule details
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/devices/packetCapture/schedules"

        body_params = [
            "devices",
            "name",
            "notes",
            "duration",
            "filterExpression",
            "enabled",
            "schedule",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def bulkOrganizationDevicesPacketCaptureSchedulesDelete(self, organizationId: str, scheduleIds: list, **kwargs):
        """
        **Delete packet capture schedules**
        https://developer.cisco.com/meraki/api-v1/#!bulk-organization-devices-packet-capture-schedules-delete

        - organizationId (string): Organization ID
        - scheduleIds (array): Delete the packet capture schedules of the specified schedule ids
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/devices/packetCapture/schedules/bulkDelete"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def reorderOrganizationDevicesPacketCaptureSchedules(self, organizationId: str, order: list, **kwargs):
        """
        **Bulk update priorities of pcap schedules**
        https://developer.cisco.com/meraki/api-v1/#!reorder-organization-devices-packet-capture-schedules

        - organizationId (string): Organization ID
        - order (array): Array of schedule IDs and their priorities to reorder.
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/devices/packetCapture/schedules/reorder"

        body_params = [
            "order",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "reorder",
            "body": payload,
        }
        return action

    def updateOrganizationDevicesPacketCaptureSchedule(self, organizationId: str, scheduleId: str, devices: list, **kwargs):
        """
        **Update a schedule for packet capture. Eligible device families are switches, wireless access points, and Catalyst routers. All devices must belong to the schedule's network. Catalyst router updates require an existing schedule with at least one device and every scheduled device must be a Catalyst router. Campus Gateways are excluded.**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-devices-packet-capture-schedule

        - organizationId (string): Organization ID
        - scheduleId (string): Schedule ID
        - devices (array): device details
        - name (string): Name of the packet capture file
        - notes (string): Reason for capture
        - duration (integer): Duration of the capture in seconds
        - filterExpression (string): Filter expression for the capture
        - enabled (boolean): Enable or disable the schedule
        - schedule (object): Schedule details
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        scheduleId = urllib.parse.quote(scheduleId, safe="")
        resource = f"/organizations/{organizationId}/devices/packetCapture/schedules/{scheduleId}"

        body_params = [
            "devices",
            "name",
            "notes",
            "duration",
            "filterExpression",
            "enabled",
            "schedule",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def deleteOrganizationDevicesPacketCaptureSchedule(self, organizationId: str, scheduleId: str):
        """
        **Delete schedule from cloud**
        https://developer.cisco.com/meraki/api-v1/#!delete-organization-devices-packet-capture-schedule

        - organizationId (string): Organization ID
        - scheduleId (string): Delete the capture schedules of the specified capture schedule id
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        scheduleId = urllib.parse.quote(scheduleId, safe="")
        resource = f"/organizations/{organizationId}/devices/packetCapture/schedules/{scheduleId}"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def tasksOrganizationDevicesPacketCapture(self, organizationId: str, packetId: str, task: str, **kwargs):
        """
        **Enqueues a task for a specific packet capture. This endpoint has a sustained rate limit of one request every 60 seconds.**
        https://developer.cisco.com/meraki/api-v1/#!tasks-organization-devices-packet-capture

        - organizationId (string): Organization ID
        - packetId (string): Packet ID
        - task (string): Type of task to enqueue. It can be one of: ["analysis", "reasoning", "summary", "highlights", "title", "flow"]
        - networkId (string): Parameter to validate authorization by network access
        """

        kwargs.update(locals())

        if "task" in kwargs:
            options = ["analysis", "flow", "highlights", "reasoning", "summary", "title"]
            assert kwargs["task"] in options, f'''"task" cannot be "{kwargs["task"]}", & must be set to one of: {options}'''

        organizationId = urllib.parse.quote(organizationId, safe="")
        packetId = urllib.parse.quote(packetId, safe="")
        resource = f"/organizations/{organizationId}/devices/packetCaptures/{packetId}/tasks"

        body_params = [
            "networkId",
            "task",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "enqueue_task",
            "body": payload,
        }
        return action

    def bulkOrganizationDevicesPlacementPositionsUpdate(self, organizationId: str, serials: list, **kwargs):
        """
        **Bulk update the attributes related to positions for provided devices**
        https://developer.cisco.com/meraki/api-v1/#!bulk-organization-devices-placement-positions-update

        - organizationId (string): Organization ID
        - serials (array): List of device serials on a floor plan to update
        - height (object): Height of the devices on the floor plan
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/devices/placement/positions/bulkUpdate"

        body_params = [
            "serials",
            "height",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "bulk_update",
            "body": payload,
        }
        return action

    def createOrganizationDevicesSoftwareMaintenanceUpdatesEvent(
        self, organizationId: str, network: dict, productType: str, updateIds: list, **kwargs
    ):
        """
        **Create an SMU install event for a network and product type in the organization. The caller must have write access to the network, and each updateId must identify an SMU available for that network and product type. Invalid or inaccessible targets fail without creating an event. A pending firmware operation on the target network returns 409 Conflict without replacing the existing event. A successful request returns 201 with a new eventId and status scheduled; installation starts at scheduledAt. If scheduledAt is omitted or in the past, the event is scheduled to start immediately; values more than one month in the future are rejected. The 201 response confirms scheduling, not installation completion; use GET to track the event status. This POST is not idempotent: a retry can create another event if the request remains eligible.**
        https://developer.cisco.com/meraki/api-v1/#!create-organization-devices-software-maintenance-updates-event

        - organizationId (string): Organization ID
        - network (object): The network to which the SMU install event applies.
        - productType (string): The product family to update. Required to identify the target product; on a combined network, it selects which product family the SMU install event applies to.
        - updateIds (array): IDs of the SMUs to install. Maximum 20 values.
        - scheduledAt (string): The ISO 8601 timestamp in the network's local time zone when the SMU install event is scheduled to start. Values more than one month in the future are rejected; a past value is normalized to the current time. If omitted, the SMU install event is scheduled immediately.
        - strategy (string): The strategy used to perform the software maintenance update. Applies only to campusGateway products; a supplied value is ignored for switch events and the response strategy is null. If omitted for campusGateway, the network's configured default strategy is used.
        """

        kwargs.update(locals())

        if "productType" in kwargs:
            options = ["campusGateway", "switch"]
            assert kwargs["productType"] in options, (
                f'''"productType" cannot be "{kwargs["productType"]}", & must be set to one of: {options}'''
            )
        if "strategy" in kwargs:
            options = ["minimizeClientDowntime", "minimizeUpdateTime"]
            assert kwargs["strategy"] in options, (
                f'''"strategy" cannot be "{kwargs["strategy"]}", & must be set to one of: {options}'''
            )

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/devices/software/maintenance/updates/events"

        body_params = [
            "network",
            "productType",
            "scheduledAt",
            "strategy",
            "updateIds",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def updateOrganizationDevicesSoftwareMaintenanceUpdatesEvent(
        self, organizationId: str, eventId: str, scheduledAt: str, **kwargs
    ):
        """
        **Reschedule an SMU install event within an organization. Only scheduled events with scheduledAt more than one hour away can be updated. Requests for started, completed, or canceled events, or scheduled events within one hour of scheduledAt, return 400 Bad Request. A supplied scheduledAt more than one month in the future is rejected; a past value is normalized to the current time. scheduledAt is required. Empty requests return 400 Bad Request.**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-devices-software-maintenance-updates-event

        - organizationId (string): Organization ID
        - eventId (string): Event ID
        - scheduledAt (string): The ISO 8601 timestamp in the network's local time zone when the SMU install event is scheduled to start. Values more than one month in the future are rejected; a past value is normalized to the current time.
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        eventId = urllib.parse.quote(eventId, safe="")
        resource = f"/organizations/{organizationId}/devices/software/maintenance/updates/events/{eventId}"

        body_params = [
            "scheduledAt",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def cancelOrganizationDevicesSoftwareMaintenanceUpdatesEvent(self, organizationId: str, eventId: str):
        """
        **Cancel a scheduled SMU install event within an organization. Cancellation is allowed only when the event has status scheduled and scheduledAt is more than one hour away. Requests for started or completed events, or scheduled events within one hour of scheduledAt, return 400 Bad Request. Updates on individual template child networks cannot be canceled directly. Repeating a request for an already canceled event is idempotent and returns 200 with the unchanged event, including its existing cancelledAt. A successful cancellation returns the event with status canceled and cancelledAt set.**
        https://developer.cisco.com/meraki/api-v1/#!cancel-organization-devices-software-maintenance-updates-event

        - organizationId (string): Organization ID
        - eventId (string): Event ID
        """

        organizationId = urllib.parse.quote(organizationId, safe="")
        eventId = urllib.parse.quote(eventId, safe="")
        resource = f"/organizations/{organizationId}/devices/software/maintenance/updates/events/{eventId}/cancel"

        action = {
            "resource": resource,
            "operation": "cancel",
        }
        return action

    def updateOrganizationEarlyAccessFeaturesOptIn(self, organizationId: str, optInId: str, **kwargs):
        """
        **Update an early access feature opt-in for an organization**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-early-access-features-opt-in

        - organizationId (string): Organization ID
        - optInId (string): Opt in ID
        - limitScopeToNetworks (array): A list of network IDs to apply the opt-in to
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        optInId = urllib.parse.quote(optInId, safe="")
        resource = f"/organizations/{organizationId}/earlyAccess/features/optIns/{optInId}"

        body_params = [
            "limitScopeToNetworks",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def updateOrganizationExtensionsSdwanmanagerInterconnect(
        self, organizationId: str, interconnectId: str, name: str, status: str, **kwargs
    ):
        """
        **Update name and status of an Interconnect**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-extensions-sdwanmanager-interconnect

        - organizationId (string): Organization ID
        - interconnectId (string): Interconnect ID
        - name (string): Interconnect name
        - status (string): Interconnect status
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        interconnectId = urllib.parse.quote(interconnectId, safe="")
        resource = f"/organizations/{organizationId}/extensions/sdwanmanager/interconnects/{interconnectId}"

        body_params = [
            "name",
            "status",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def createOrganizationExtensionsThousandEyesNetwork(self, organizationId: str, enabled: bool, networkId: str, **kwargs):
        """
        **Add a ThousandEyes agent for this network. Only valid for networks with access to Meraki Insight. Organization must have a ThousandEyes account connected to perform this action.**
        https://developer.cisco.com/meraki/api-v1/#!create-organization-extensions-thousand-eyes-network

        - organizationId (string): Organization ID
        - enabled (boolean): Whether or not the ThousandEyes agent is enabled for the network.
        - networkId (string): Network that will have the ThousandEyes agent installed on.
        - tests (array): An array of tests to be created
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/extensions/thousandEyes/networks"

        body_params = [
            "enabled",
            "networkId",
            "tests",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def updateOrganizationExtensionsThousandEyesNetwork(self, organizationId: str, networkId: str, enabled: bool, **kwargs):
        """
        **Update a ThousandEyes agent from this network. Only valid for networks with access to Meraki Insight. Organization must have a ThousandEyes account connected to perform this action.**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-extensions-thousand-eyes-network

        - organizationId (string): Organization ID
        - networkId (string): Network ID
        - enabled (boolean): Whether or not the ThousandEyes agent is enabled for the network.
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        networkId = urllib.parse.quote(networkId, safe="")
        resource = f"/organizations/{organizationId}/extensions/thousandEyes/networks/{networkId}"

        body_params = [
            "enabled",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def deleteOrganizationExtensionsThousandEyesNetwork(self, organizationId: str, networkId: str):
        """
        **Delete a ThousandEyes agent from this network. Only valid for networks with access to Meraki Insight. Organization must have a ThousandEyes account connected to perform this action.**
        https://developer.cisco.com/meraki/api-v1/#!delete-organization-extensions-thousand-eyes-network

        - organizationId (string): Organization ID
        - networkId (string): Network ID
        """

        organizationId = urllib.parse.quote(organizationId, safe="")
        networkId = urllib.parse.quote(networkId, safe="")
        resource = f"/organizations/{organizationId}/extensions/thousandEyes/networks/{networkId}"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def createOrganizationExtensionsThousandEyesTest(self, organizationId: str, **kwargs):
        """
        **Create a ThousandEyes test based on a provided test template. Only valid for networks with access to Meraki Insight. Organization must have a ThousandEyes account connected to perform this action.**
        https://developer.cisco.com/meraki/api-v1/#!create-organization-extensions-thousand-eyes-test

        - organizationId (string): Organization ID
        - tests (array): An array of tests to be created
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/extensions/thousandEyes/tests"

        body_params = [
            "tests",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def createOrganizationIamAdminRole(self, organizationId: str, name: str, **kwargs):
        """
        **Add a custom role containing a set of permissions**
        https://developer.cisco.com/meraki/api-v1/#!create-organization-iam-admin-role

        - organizationId (string): Organization ID
        - name (string): Name of the custom role
        - description (string): Description of the custom role
        - permissions (array): Allowed permissions are: appliance_read, appliance_write, switch_read, switch_write, wireless_read, wireless_write, firewall:deny, firewall:read, firewall:write, content_filtering:deny, content_filtering:read, content_filtering:write, threat_protection:deny, threat_protection:read, threat_protection:write, ssids:deny, ssids:read, ssids:write, client_vpn:deny, client_vpn:read, client_vpn:write, camera:deny, camera:read, camera:write, switch_list:deny, switch_list:read, switch_list:write, switch_ports:deny, switch_ports:read, switch_ports:write, switch_access_policies:deny, switch_access_policies:read, switch_access_policies:write, switch_settings:deny, switch_settings:read, switch_settings:write, workflows:read, workflows:write, workflows:deny, workflows:execute, sase:read, sase:write, sase:deny, licensing:read, licensing:write, licensing:deny
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/iam/admin/roles"

        body_params = [
            "name",
            "description",
            "permissions",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def bulkOrganizationIamAdminRolesAssignmentsOperate(self, organizationId: str, items: list, **kwargs):
        """
        **Assign and deassign multiple roles at once**
        https://developer.cisco.com/meraki/api-v1/#!bulk-organization-iam-admin-roles-assignments-operate

        - organizationId (string): Organization ID
        - items (array): The role assignments to create or delete
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/iam/admin/roles/assignments/bulkOperate"

        body_params = [
            "items",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "bulk_operate",
            "body": payload,
        }
        return action

    def deleteOrganizationIamAdminRole(self, organizationId: str, roleId: str):
        """
        **Remove a custom role**
        https://developer.cisco.com/meraki/api-v1/#!delete-organization-iam-admin-role

        - organizationId (string): Organization ID
        - roleId (string): Role ID
        """

        organizationId = urllib.parse.quote(organizationId, safe="")
        roleId = urllib.parse.quote(roleId, safe="")
        resource = f"/organizations/{organizationId}/iam/admin/roles/{roleId}"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def updateOrganizationIamAdminRole(self, organizationId: str, roleId: str, **kwargs):
        """
        **Edit a custom role**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-iam-admin-role

        - organizationId (string): Organization ID
        - roleId (string): Role ID
        - name (string): Name of the custom role
        - description (string): Description of the custom role
        - permissions (array): Allowed permissions are: appliance_read, appliance_write, switch_read, switch_write, wireless_read, wireless_write, firewall:deny, firewall:read, firewall:write, content_filtering:deny, content_filtering:read, content_filtering:write, threat_protection:deny, threat_protection:read, threat_protection:write, ssids:deny, ssids:read, ssids:write, client_vpn:deny, client_vpn:read, client_vpn:write, camera:deny, camera:read, camera:write, switch_list:deny, switch_list:read, switch_list:write, switch_ports:deny, switch_ports:read, switch_ports:write, switch_access_policies:deny, switch_access_policies:read, switch_access_policies:write, switch_settings:deny, switch_settings:read, switch_settings:write, workflows:read, workflows:write, workflows:deny, workflows:execute, sase:read, sase:write, sase:deny, licensing:read, licensing:write, licensing:deny
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        roleId = urllib.parse.quote(roleId, safe="")
        resource = f"/organizations/{organizationId}/iam/admin/roles/{roleId}"

        body_params = [
            "name",
            "description",
            "permissions",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def resolveOrganizationIamAdminsAdministratorsMePermissions(
        self, organizationId: str, total_pages=1, direction="next", **kwargs
    ):
        """
        **List the authenticated caller admin's permissions for an organization. Org-wide read and write admins receive a single organization-scoped permission item instead of per-network items. Scoped callers receive the network resources they can access in the requested organization, along with the effective allowed action for each resource.**
        https://developer.cisco.com/meraki/api-v1/#!resolve-organization-iam-admins-administrators-me-permissions

        - organizationId (string): Organization ID
        - total_pages (integer or string): use with perPage to get total results up to total_pages*perPage; -1 or "all" for all pages
        - direction (string): direction to paginate, either "next" (default) or "prev" page
        - perPage (integer): The number of entries per page returned. Acceptable range is 3 - 1000. Default is 100.
        - startingAfter (string): A token used by the server to indicate the start of the page. Often this is a timestamp or an ID but it is not limited to those. This parameter should not be defined by client applications. The link for the first, last, prev, or next page in the HTTP Link header should define it.
        - endingBefore (string): A token used by the server to indicate the end of the page. Often this is a timestamp or an ID but it is not limited to those. This parameter should not be defined by client applications. The link for the first, last, prev, or next page in the HTTP Link header should define it.
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/iam/admins/administrators/me/permissions/resolve"

        body_params = [
            "perPage",
            "startingAfter",
            "endingBefore",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "permissions/resolve",
            "body": payload,
        }
        return action

    def disableOrganizationIntegrationsXdrNetworks(self, organizationId: str, networks: list, **kwargs):
        """
        **Disable XDR on networks**
        https://developer.cisco.com/meraki/api-v1/#!disable-organization-integrations-xdr-networks

        - organizationId (string): Organization ID
        - networks (array): List containing the network ID and the product type to disable XDR on
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/integrations/xdr/networks/disable"

        body_params = [
            "networks",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "disable",
            "body": payload,
        }
        return action

    def enableOrganizationIntegrationsXdrNetworks(self, organizationId: str, networks: list, **kwargs):
        """
        **Enable XDR on networks**
        https://developer.cisco.com/meraki/api-v1/#!enable-organization-integrations-xdr-networks

        - organizationId (string): Organization ID
        - networks (array): List containing the network ID and the product type to enable XDR on
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/integrations/xdr/networks/enable"

        body_params = [
            "networks",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "enable",
            "body": payload,
        }
        return action

    def claimOrganizationInventoryOrders(self, organizationId: str, claimId: str, **kwargs):
        """
        **Claim an order by the secure unique order claim number, the order claim id**
        https://developer.cisco.com/meraki/api-v1/#!claim-organization-inventory-orders

        - organizationId (string): Organization ID
        - claimId (string): The unique order claim id
        - subscriptions (array): The individual subscriptions to claim
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/inventory/orders/claim"

        body_params = [
            "claimId",
            "subscriptions",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "claim",
            "body": payload,
        }
        return action

    def assignOrganizationLicensesSeats(self, organizationId: str, licenseId: str, networkId: str, seatCount: int, **kwargs):
        """
        **Assign SM seats to a network. This will increase the managed SM device limit of the network**
        https://developer.cisco.com/meraki/api-v1/#!assign-organization-licenses-seats

        - organizationId (string): Organization ID
        - licenseId (string): The ID of the SM license to assign seats from
        - networkId (string): The ID of the SM network to assign the seats to
        - seatCount (integer): The number of seats to assign to the SM network. Must be less than or equal to the total number of seats of the license
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/licenses/assignSeats"

        body_params = [
            "licenseId",
            "networkId",
            "seatCount",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "assignSeats",
            "body": payload,
        }
        return action

    def moveOrganizationLicenses(self, organizationId: str, destOrganizationId: str, licenseIds: list, **kwargs):
        """
        **Move licenses to another organization. This will also move any devices that the licenses are assigned to**
        https://developer.cisco.com/meraki/api-v1/#!move-organization-licenses

        - organizationId (string): Organization ID
        - destOrganizationId (string): The ID of the organization to move the licenses to
        - licenseIds (array): A list of IDs of licenses to move to the new organization
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/licenses/move"

        body_params = [
            "destOrganizationId",
            "licenseIds",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "move",
            "body": payload,
        }
        return action

    def moveOrganizationLicensesSeats(
        self, organizationId: str, destOrganizationId: str, licenseId: str, seatCount: int, **kwargs
    ):
        """
        **Move SM seats to another organization**
        https://developer.cisco.com/meraki/api-v1/#!move-organization-licenses-seats

        - organizationId (string): Organization ID
        - destOrganizationId (string): The ID of the organization to move the SM seats to
        - licenseId (string): The ID of the SM license to move the seats from
        - seatCount (integer): The number of seats to move to the new organization. Must be less than or equal to the total number of seats of the license
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/licenses/moveSeats"

        body_params = [
            "destOrganizationId",
            "licenseId",
            "seatCount",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "moveSeats",
            "body": payload,
        }
        return action

    def renewOrganizationLicensesSeats(self, organizationId: str, licenseIdToRenew: str, unusedLicenseId: str, **kwargs):
        """
        **Renew SM seats of a license. This will extend the license expiration date of managed SM devices covered by this license**
        https://developer.cisco.com/meraki/api-v1/#!renew-organization-licenses-seats

        - organizationId (string): Organization ID
        - licenseIdToRenew (string): The ID of the SM license to renew. This license must already be assigned to an SM network
        - unusedLicenseId (string): The SM license to use to renew the seats on 'licenseIdToRenew'. This license must have at least as many seats available as there are seats on 'licenseIdToRenew'
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/licenses/renewSeats"

        body_params = [
            "licenseIdToRenew",
            "unusedLicenseId",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "renewSeats",
            "body": payload,
        }
        return action

    def updateOrganizationLicense(self, organizationId: str, licenseId: str, **kwargs):
        """
        **Update a license**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-license

        - organizationId (string): Organization ID
        - licenseId (string): License ID
        - deviceSerial (string): The serial number of the device to assign this license to. Set this to  null to unassign the license. If a different license is already active on the device, this parameter will control queueing/dequeuing this license.
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        licenseId = urllib.parse.quote(licenseId, safe="")
        resource = f"/organizations/{organizationId}/licenses/{licenseId}"

        body_params = [
            "deviceSerial",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def updateOrganizationLoginSecurity(self, organizationId: str, **kwargs):
        """
        **Update the login security settings for an organization**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-login-security

        - organizationId (string): Organization ID
        - enforcePasswordExpiration (boolean): Boolean indicating whether users are forced to change their password every X number of days.
        - passwordExpirationDays (integer): Number of days after which users will be forced to change their password.
        - enforceDifferentPasswords (boolean): Boolean indicating whether users, when setting a new password, are forced to choose a new password that is different from any past passwords.
        - numDifferentPasswords (integer): Number of recent passwords that new password must be distinct from.
        - enforceStrongPasswords (boolean): Deprecated. Values of 'false' are always ignored.
        - minimumPasswordLength (integer): Minimum number of characters required in admins' passwords.
        - enforceAccountLockout (boolean): Boolean indicating whether users' Dashboard accounts will be locked out after a specified number of consecutive failed login attempts.
        - accountLockoutAttempts (integer): Number of consecutive failed login attempts after which users' accounts will be locked.
        - enforceIdleTimeout (boolean): Boolean indicating whether users will be logged out after being idle for the specified number of minutes.
        - idleTimeoutMinutes (integer): Number of minutes users can remain idle before being logged out of their accounts.
        - enforceTwoFactorAuth (boolean): Boolean indicating whether users in this organization will be required to use an extra verification code when logging in to Dashboard. This code will be sent to their mobile phone via SMS, or can be generated by the authenticator application.
        - enforceLoginIpRanges (boolean): Boolean indicating whether organization will restrict access to Dashboard (including the API) from certain IP addresses.
        - loginIpRanges (array): List of acceptable IP ranges. Entries can be single IP addresses, IP address ranges, and CIDR subnets.
        - enforceLockedIpSessions (boolean): Boolean indicating whether Dashboard sessions are locked to the IP address from which they were established. Only applicable to organizations that support locked-IP sessions; otherwise the parameter is ignored.
        - apiAuthentication (object): Details for indicating whether organization will restrict access to API (but not Dashboard) to certain IP addresses.
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/loginSecurity"

        body_params = [
            "enforcePasswordExpiration",
            "passwordExpirationDays",
            "enforceDifferentPasswords",
            "numDifferentPasswords",
            "enforceStrongPasswords",
            "minimumPasswordLength",
            "enforceAccountLockout",
            "accountLockoutAttempts",
            "enforceIdleTimeout",
            "idleTimeoutMinutes",
            "enforceTwoFactorAuth",
            "enforceLoginIpRanges",
            "loginIpRanges",
            "enforceLockedIpSessions",
            "apiAuthentication",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def deleteMcfOrganization(self, organizationId: str):
        """
        **Removes an active or suspended Multicloud Fabric organization from active use while retaining its configuration and related resource records. Remove all integrations and Sites, including Sites that are not onboarded, and all VPC and Site onboardings before deletion. If Site-to-Cloud is enabled, disable it to remove its Meraki integration. Incomplete, failed, and removal-in-progress onboardings also block deletion. A successful removal allows the same Meraki Dashboard organization to onboard again as a new Multicloud Fabric organization. Repeating removal before onboarding again returns 404.**
        https://developer.cisco.com/meraki/api-v1/#!delete-mcf-organization

        - organizationId (string): Organization ID
        """

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/mcf"

        action = {
            "resource": resource,
            "operation": "batch",
        }
        return action

    def syncAutovpnConnectors(self, organizationId: str):
        """
        **Starts asynchronous reconciliation of MCF AutoVPN connectors and available regions.**
        https://developer.cisco.com/meraki/api-v1/#!sync-autovpn-connectors

        - organizationId (string): Organization ID
        """

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/mcf/autovpn/connectors/sync"

        action = {
            "resource": resource,
            "operation": "batch",
        }
        return action

    def disableAutovpnSiteToCloud(self, organizationId: str):
        """
        **Starts asynchronous organization-wide AutoVPN site-to-cloud offboarding.**
        https://developer.cisco.com/meraki/api-v1/#!disable-autovpn-site-to-cloud

        - organizationId (string): Organization ID
        """

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/mcf/autovpn/siteToCloud"

        action = {
            "resource": resource,
            "operation": "batch",
        }
        return action

    def offboardAutovpnSpokes(self, organizationId: str, spokes: list, **kwargs):
        """
        **Detaches the requested Meraki AutoVPN spokes from their MCF regions.**
        https://developer.cisco.com/meraki/api-v1/#!offboard-autovpn-spokes

        - organizationId (string): Organization ID
        - spokes (array): Spoke networks to detach. Must name at least one network.
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/mcf/autovpn/sites/offboard"

        body_params = [
            "spokes",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "batch",
            "body": payload,
        }
        return action

    def onboardAutovpnSites(self, organizationId: str, **kwargs):
        """
        **Starts asynchronous AutoVPN site-to-cloud onboarding for the requested spoke networks.**
        https://developer.cisco.com/meraki/api-v1/#!onboard-autovpn-sites

        - organizationId (string): Organization ID
        - spokes (array): Optional spoke networks and their desired MCF regions. Omit this field to perform hub-only onboarding.
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/mcf/autovpn/sites/onboard"

        body_params = [
            "spokes",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "batch",
            "body": payload,
        }
        return action

    def offboardAutovpnSpoke(self, organizationId: str, networkId: str):
        """
        **Detaches a Meraki AutoVPN spoke from its MCF regions.**
        https://developer.cisco.com/meraki/api-v1/#!offboard-autovpn-spoke

        - organizationId (string): Organization ID
        - networkId (string): Network ID
        """

        organizationId = urllib.parse.quote(organizationId, safe="")
        networkId = urllib.parse.quote(networkId, safe="")
        resource = f"/organizations/{organizationId}/mcf/autovpn/spokes/{networkId}"

        action = {
            "resource": resource,
            "operation": "batch",
        }
        return action

    def replaceAutovpnSpokeRegions(self, organizationId: str, networkId: str, regionIds: list, **kwargs):
        """
        **Replaces the complete desired MCF region set for a Meraki AutoVPN spoke.**
        https://developer.cisco.com/meraki/api-v1/#!replace-autovpn-spoke-regions

        - organizationId (string): Organization ID
        - networkId (string): Network ID
        - regionIds (array): Complete desired set of MCF region identifiers.
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        networkId = urllib.parse.quote(networkId, safe="")
        resource = f"/organizations/{organizationId}/mcf/autovpn/spokes/{networkId}/regions"

        body_params = [
            "regionIds",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "batch",
            "body": payload,
        }
        return action

    def createIntegration(self, organizationId: str, provider: str, accessRights: list, **kwargs):
        """
                **Creates an AWS, Microsoft Azure, or Google Cloud integration for the specified Meraki Dashboard organization and starts initial cloud-resource discovery. The `provider` value selects the matching credential object; credential objects for other providers are ignored. For Azure or Google Cloud, a supplied `acknowledgedAccountIds` array requires a fresh comparison against the currently accessible account ID set before creation. A changed set returns `409` with the current account scope, and the integration is not created. Omission or `null` preserves creation without this comparison. The `201` response confirms that the integration was created and discovery was accepted for separate processing, not that discovery completed.**
                https://developer.cisco.com/meraki/api-v1/#!create-integration

                - organizationId (string): Organization ID
                - provider (string): Cloud provider for the new integration. The value selects the credential object used by the request:

        - `aws` — Amazon Web Services; requires `aws` role details.
        - `azure` — Microsoft Azure; requires `azure` service-principal credentials.
        - `gcp` — Google Cloud; requires `gcp` service-account credentials.

        Public creation does not accept `meraki`; Multicloud Fabric manages that integration
        for Site discovery. Credential objects for providers other than the
        selected value are ignored.
                - accessRights (array): One or more requested provider capability bundles for the integration. Multicloud Fabric validates and stores these values, but they are not operation-time authorization switches.

        - `discover` — Requests permissions used to inventory accounts or projects, networks, subnets, routing, and related metadata.
        - `create_onboarding_resources` — Requests permissions used to create supported provider-side gateway and VPN resources during onboarding.
        - `update_vpc` — Requests permissions associated with modifying supported cloud-network resources.
                - acknowledgedAccountIds (array): Provider-native IDs presented when the customer acknowledged account scope: Azure subscription IDs for `azure`, or Google Cloud project IDs for `gcp`. When supplied, creation requires the current accessible account ID set to equal this set. Comparison ignores leading and trailing whitespace in both sets and ignores letter case for Azure subscription IDs. Google Cloud project IDs remain case-sensitive. IDs are deduplicated after these comparison rules are applied. Order and display-name changes do not affect comparison. A difference returns `409` with the current scope for review and renewed acknowledgement. The returned scope preserves the IDs from the preview.

        Omission or `null` preserves creation without an acknowledged-scope check. An empty array acknowledges a scope with no accessible accounts and still requires a fresh comparison. IDs must contain a non-whitespace character. This field is ignored for `aws`.
                - aws (object): AWS assumed-role details. Required when `provider` is `aws`; otherwise this object is not used.
                - gcp (object): Google Cloud service-account credentials and optional parent scope. Required when `provider` is `gcp`; otherwise this object is not used.
                - azure (object): Microsoft Azure service-principal credentials. Required when `provider` is `azure`; otherwise this object is not used.
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/mcf/integrations"

        body_params = [
            "acknowledgedAccountIds",
            "provider",
            "accessRights",
            "aws",
            "gcp",
            "azure",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "batch",
            "body": payload,
        }
        return action

    def previewAzureAccounts(self, organizationId: str, tenantId: str, clientId: str, clientSecret: str, **kwargs):
        """
        **Validates proposed Microsoft Azure service-principal credentials and returns the Azure subscriptions accessible to them. The preview does not create an integration or modify existing Multicloud Fabric account and network state.**
        https://developer.cisco.com/meraki/api-v1/#!preview-azure-accounts

        - organizationId (string): Organization ID
        - tenantId (string): Microsoft Entra tenant (directory) ID that contains the service principal.
        - clientId (string): Microsoft Entra application (client) ID of the service principal whose subscription access is previewed.
        - clientSecret (string): Client secret used to authenticate the Azure service principal for this preview. This request-only value is not returned.
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/mcf/integrations/accounts/azure/preview"

        body_params = [
            "tenantId",
            "clientId",
            "clientSecret",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "batch",
            "body": payload,
        }
        return action

    def previewGcpAccounts(self, organizationId: str, keyJson: str, **kwargs):
        """
                **Validates proposed Google Cloud service-account credentials and returns the Google Cloud projects accessible to them. The optional parent scope expands the preview to projects beneath one organization or folder; the preview does not create an integration or modify existing Multicloud Fabric account and network state.**
                https://developer.cisco.com/meraki/api-v1/#!preview-gcp-accounts

                - organizationId (string): Organization ID
                - keyJson (string): Complete Google Cloud service-account key JSON used to authenticate this preview. This request-only value is not returned.
                - parentType (string): Optional Google Cloud resource type beneath which accessible projects are previewed.

        - `organization` — Preview projects beneath the Google Cloud organization identified by `parentId`.
        - `folder` — Preview projects beneath the Google Cloud folder identified by `parentId`.

        `parentType` and `parentId` must either both be supplied or both be omitted. When both are omitted, the preview is limited to the project identified by `keyJson`.
                - parentId (string): Numeric Google Cloud organization or folder resource ID selected by `parentType`. Supply it together with `parentType`; omit both fields to preview only the service account's project.
        """

        kwargs.update(locals())

        if "parentType" in kwargs:
            options = ["folder", "organization"]
            assert kwargs["parentType"] in options, (
                f'''"parentType" cannot be "{kwargs["parentType"]}", & must be set to one of: {options}'''
            )

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/mcf/integrations/accounts/gcp/preview"

        body_params = [
            "keyJson",
            "parentType",
            "parentId",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "batch",
            "body": payload,
        }
        return action

    def deleteIntegration(self, organizationId: str, integrationId: str):
        """
        **Deletes the integration and its discovered account, network, subnet, route-table, and route-table-association records. Deletion is rejected while the integration has onboarded networks.**
        https://developer.cisco.com/meraki/api-v1/#!delete-integration

        - organizationId (string): Organization ID
        - integrationId (string): Integration ID
        """

        organizationId = urllib.parse.quote(organizationId, safe="")
        integrationId = urllib.parse.quote(integrationId, safe="")
        resource = f"/organizations/{organizationId}/mcf/integrations/{integrationId}"

        action = {
            "resource": resource,
            "operation": "batch",
        }
        return action

    def updateIntegrationCredentials(self, organizationId: str, integrationId: str, **kwargs):
        """
        **Replace the principal for an existing cloud integration while preserving integration, account, and network state**
        https://developer.cisco.com/meraki/api-v1/#!update-integration-credentials

        - organizationId (string): Organization ID
        - integrationId (string): Integration ID
        - aws (object): Replacement AWS IAM role principal for an existing integration
        - azure (object): Replacement Azure service principal credentials for an existing integration
        - gcp (object): Replacement GCP service account key JSON for an existing integration
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        integrationId = urllib.parse.quote(integrationId, safe="")
        resource = f"/organizations/{organizationId}/mcf/integrations/{integrationId}/credentials"

        body_params = [
            "aws",
            "azure",
            "gcp",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "batch",
            "body": payload,
        }
        return action

    def rotateIntegrationCredentials(self, organizationId: str, integrationId: str, **kwargs):
        """
        **Replaces secret material for an existing Microsoft Azure or Google Cloud integration after validating that the credential belongs to the existing principal. Rotation preserves the Azure tenant and client ID or the Google Cloud project and service-account identity, and does not change discovered accounts or networks. AWS integrations are not supported by this operation.**
        https://developer.cisco.com/meraki/api-v1/#!rotate-integration-credentials

        - organizationId (string): Organization ID
        - integrationId (string): Integration ID
        - azure (object): Replacement client secret for an Azure integration. Supply this field only when rotating an Azure integration.
        - gcp (object): Replacement service-account key for a Google Cloud integration. Supply this field only when rotating a GCP integration.
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        integrationId = urllib.parse.quote(integrationId, safe="")
        resource = f"/organizations/{organizationId}/mcf/integrations/{integrationId}/credentials/secret"

        body_params = [
            "azure",
            "gcp",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "batch",
            "body": payload,
        }
        return action

    def discoverIntegration(self, organizationId: str, integrationId: str):
        """
        **Starts cloud-resource discovery for the integration identified by `integrationId`. A successful response confirms that the discovery request was accepted for separate processing, not that discovery completed. Use the integration detail or status-history operation to track subsequent state.**
        https://developer.cisco.com/meraki/api-v1/#!discover-integration

        - organizationId (string): Organization ID
        - integrationId (string): Integration ID
        """

        organizationId = urllib.parse.quote(organizationId, safe="")
        integrationId = urllib.parse.quote(integrationId, safe="")
        resource = f"/organizations/{organizationId}/mcf/integrations/{integrationId}/discover"

        action = {
            "resource": resource,
            "operation": "batch",
        }
        return action

    def confirmRemovedResourcesBulk(self, organizationId: str, **kwargs):
        """
                **Accepts up to 100 explicitly identified resources or selects at most 100
        top-level matches. Explicit targets plus the missing child networks of
        each selected account must not exceed 100; child subnets processed for a
        network do not count toward that request-size limit and can make the returned
        outcome count exceed 100. Resources are processed in dependency order
        without rolling back earlier results, so HTTP 200 can contain `conflict`
        or `failed` per-resource outcomes.**
                https://developer.cisco.com/meraki/api-v1/#!confirm-removed-resources-bulk

                - organizationId (string): Organization ID
                - resourceIds (object): Explicit Multicloud Fabric UUIDs keyed by `account`, `network`, or `subnet`. Duplicate
        type/UUID pairs are processed once. The request can contain at most 100
        IDs across all keys. After duplicates are removed, request-size
        validation also counts the missing child networks of selected accounts; child
        subnets expanded from selected networks do not count toward that limit.
                - selection (object): Scoped server-side selection used instead of `resourceIds`.
                - lifecycleStatuses (array): Lifecycle values eligible for this request.

        - `pending_removal` — Confirm resources awaiting first confirmation.
        - `teardown_failed` — Retry resources whose teardown failed.

        With server-side selection, omission defaults to `pending_removal`.
                - confirmInfrastructureTeardown (boolean): Explicitly permits required provider-infrastructure teardown across the
        selection. `false` or omission can produce per-resource conflicts.
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/mcf/removedResources/bulk/confirm"

        body_params = [
            "resourceIds",
            "selection",
            "lifecycleStatuses",
            "confirmInfrastructureTeardown",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "batch",
            "body": payload,
        }
        return action

    def confirmRemovedResource(self, organizationId: str, resourceType: str, resourceId: str, **kwargs):
        """
                **Confirms one discovery-missing account, network, or subnet. Confirmation
        can start asynchronous infrastructure teardown and return
        `teardown_in_progress`; it does not mean deletion is complete. A network
        confirmation processes its missing child subnets before the network and
        conflicts when it has more than 100 such subnets. An account confirmation
        similarly processes its missing child networks first and conflicts when
        it has more than 100 such networks; each child network applies its own
        child-subnet limit.**
                https://developer.cisco.com/meraki/api-v1/#!confirm-removed-resource

                - organizationId (string): Organization ID
                - resourceType (string): Resource type
                - resourceId (string): Resource ID
                - confirmInfrastructureTeardown (boolean): Explicit acknowledgement that provider infrastructure may be torn down.
        Set to `true` when an onboarded network, or an account containing one,
        requires infrastructure cleanup. `false` or omission does not authorize
        that teardown and can produce a conflict.
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resourceType = urllib.parse.quote(resourceType, safe="")
        resourceId = urllib.parse.quote(resourceId, safe="")
        resource = f"/organizations/{organizationId}/mcf/removedResources/{resourceType}/{resourceId}/confirm"

        body_params = [
            "confirmInfrastructureTeardown",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "batch",
            "body": payload,
        }
        return action

    def claimOrganizationSubscription(
        self, organizationId: str, type: str, ccwWebOrderSubscriptionRefIdPair: dict, termsAcceptance: dict, **kwargs
    ):
        """
        **Claims a CCW subscription using its original Web Order ID and subscription reference ID. Creates the Multicloud Fabric organization if needed and records acceptance of the current commercial terms. An already claimed purchase returns a conflict, including when requested by its owner. When the organization has no `ACTIVE` CCW subscriptions, the purchase's coverage must have started by the current UTC day. Otherwise, it must start on the UTC day immediately after the latest term of the organization's `ACTIVE` CCW subscriptions ends; that start may be in the future. Only `ACTIVE` CCW subscriptions establish this coverage boundary; `PENDING`, `CANCELLED`, and `EXPIRED` purchases do not. Gaps and overlaps with active coverage are rejected. An organization can claim only one future paid subscription at a time: another claim is rejected when it already has two or more `ACTIVE` CCW subscriptions. Each subscription counts once regardless of its number of terms. When one `ACTIVE` CCW subscription exists, turn off its auto-renewal in Cisco Commerce Workspace (CCW) before claiming another purchase. Trial, cancelled, and expired subscriptions do not count toward this limit. Claiming a CCW purchase cancels an existing active trial and closes its open term at the claim time, preserving trial history and usage. When the claim creates an organization, the optional `MCF-Shell` header records its creation source: `meraki` (Meraki Dashboard) or `ccc` (Cisco Cloud Control). Only one exact, case-sensitive value is recognized. Missing or invalid values, including repeated headers, record `api` (direct API access) without causing a request error. The source is not returned in the response. Existing organizations retain their original source, including an unknown source.**
        https://developer.cisco.com/meraki/api-v1/#!claim-organization-subscription

        - organizationId (string): Organization ID
        - type (string): `ccw_web_order_subscription_ref_id_pair` selects a claim using the CCW Web Order ID and subscription reference ID.
        - ccwWebOrderSubscriptionRefIdPair (object): Original identifiers for the same CCW purchase. Values must match exactly, including capitalization and spaces.
        - termsAcceptance (object): Acceptance of a displayed agreement version.
        """

        kwargs = locals()

        if "type" in kwargs:
            options = ["ccw_web_order_subscription_ref_id_pair"]
            assert kwargs["type"] in options, f'''"type" cannot be "{kwargs["type"]}", & must be set to one of: {options}'''

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/mcf/subscriptions/claim"

        body_params = [
            "type",
            "ccwWebOrderSubscriptionRefIdPair",
            "termsAcceptance",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "batch",
            "body": payload,
        }
        return action

    def createOrganizationTrialSubscription(self, organizationId: str, termsAcceptance: dict, **kwargs):
        """
        **Starts a Multicloud Fabric trial for an organization that has not enabled Multicloud Fabric. An organization that already has Multicloud Fabric enabled cannot start a trial. An organization that previously used a free trial cannot start another one, even after its trial ends or the Multicloud Fabric organization is deleted. The optional `MCF-Shell` header records the new organization's creation source: `meraki` (Meraki Dashboard) or `ccc` (Cisco Cloud Control). Only one exact, case-sensitive value is recognized. Missing or invalid values, including repeated headers, record `api` (direct API access) without causing a request error. The source is not returned in the response.**
        https://developer.cisco.com/meraki/api-v1/#!create-organization-trial-subscription

        - organizationId (string): Organization ID
        - termsAcceptance (object): Acceptance of a displayed agreement version.
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/mcf/subscriptions/trial"

        body_params = [
            "termsAcceptance",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "batch",
            "body": payload,
        }
        return action

    def createTag(self, organizationId: str, key: str, value: str, type: str, **kwargs):
        """
                **Finds or creates the canonical tag identity for the exact organization,
        key, value, and type tuple. The operation does not associate the tag with
        a VPC, Site, or subnet. A newly created identity can remain absent from
        ordinary discovery-backed list results until cloud discovery observes
        the same tag.**
                https://developer.cisco.com/meraki/api-v1/#!create-tag

                - organizationId (string): Organization ID
                - key (string): Provider-origin tag key. It is matched exactly, including case, and
        cannot contain a null character.
                - value (string): Provider-origin tag value. It is matched exactly, including case, and
        cannot contain a null character.
                - type (string): Tag scope. The only supported value is `network-wide`, which identifies
        a VPC- or Site-level tag rather than a subnet tag.
        """

        kwargs = locals()

        if "type" in kwargs:
            options = ["network-wide"]
            assert kwargs["type"] in options, f'''"type" cannot be "{kwargs["type"]}", & must be set to one of: {options}'''

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/mcf/tags"

        body_params = [
            "key",
            "value",
            "type",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "batch",
            "body": payload,
        }
        return action

    def acceptOrganizationTerms(self, organizationId: str, type: str, version: int, accepted: bool, **kwargs):
        """
                **Records acceptance of a terms type and version for an existing Multicloud Fabric organization**
                https://developer.cisco.com/meraki/api-v1/#!accept-organization-terms

                - organizationId (string): Organization ID
                - type (string): Type of terms to review or accept.

        - `CCW_SUBSCRIPTION`: Terms for a CCW subscription.
        - `TRIAL_SUBSCRIPTION`: Terms for a free trial.

        Each type has its own versions and acceptance records.
                - version (integer): Latest published version shown to the user. Version `0` is valid.
                - accepted (boolean): `true` confirms acceptance of this version. `false` is rejected.
        """

        kwargs = locals()

        if "type" in kwargs:
            options = ["CCW_SUBSCRIPTION", "TRIAL_SUBSCRIPTION"]
            assert kwargs["type"] in options, f'''"type" cannot be "{kwargs["type"]}", & must be set to one of: {options}'''

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/mcf/termsAndConditions/accept"

        body_params = [
            "type",
            "version",
            "accepted",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "batch",
            "body": payload,
        }
        return action

    def offboardVpcs(self, organizationId: str, vpcs: list, **kwargs):
        """
        **Validates 1–50 distinct organization-owned VPC IDs and attempts to offboard each VPC. The entire request is rejected before batch creation when its shape or identifiers are invalid, a VPC is missing, or any requested VPC belongs to an active onboarding or offboarding batch. An existing VPC with no onboarding record is instead returned as a response-only rejection; it is not added to the batch tracker and does not prevent other VPCs from being processed. A successful item means Multicloud Fabric either completed immediate cleanup for a failed onboarding with no recorded provider resources or started asynchronous teardown. The batch reports terminal outcomes only for accepted VPCs; onboarding state history reports asynchronous teardown.**
        https://developer.cisco.com/meraki/api-v1/#!offboard-vpcs

        - organizationId (string): Organization ID
        - vpcs (array): One to 50 distinct VPCs to offboard.
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/mcf/vpcs/offboard"

        body_params = [
            "vpcs",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "batch",
            "body": payload,
        }
        return action

    def onboardVpcs(self, organizationId: str, vpcs: list, **kwargs):
        """
        **Validates 1–50 distinct organization-owned VPC IDs and attempts to start onboarding for each VPC. Invalid input, a missing VPC, an unsupported workflow state, or a VPC already in an active onboarding or offboarding batch rejects the entire request before a batch is created. After validation, a start failure for one VPC does not prevent attempts for the others. A successful item means onboarding was started, not that provider resources are provisioned, the data plane is configured, or tunnels are healthy. The returned batch contains every validated request item; use it and each VPC's onboarding state history to track progress.**
        https://developer.cisco.com/meraki/api-v1/#!onboard-vpcs

        - organizationId (string): Organization ID
        - vpcs (array): One to 50 distinct VPCs to onboard. Array order is preserved in per-VPC results.
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/mcf/vpcs/onboard"

        body_params = [
            "vpcs",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "batch",
            "body": payload,
        }
        return action

    def createZtrIntent(self, organizationId: str, name: str, endpointsA: list, endpointsB: list, **kwargs):
        """
                **Creates a policy intent over the Cartesian set of endpoint-side A and
        endpoint-side B selections. An enabled request stores a `PENDING` intent
        and then requests asynchronous organization reconciliation; a
        disabled request stores a `DISABLED` intent without starting realization.
        A successful response records the desired state but does not guarantee
        that reconciliation has begun. Each side can contain at most one
        `tags` selector. Enabled Meraki-to-Meraki pairs are rejected unless at
        least one Site explicitly selects zero subnets. Disabled intents skip
        the topology check.
        To create an empty Meraki Site selection, set
        `emptySubnetSelection: true`.
        `false`, or omission of `emptySubnetSelection`, selects the whole Site,
        including future subnets.**
                https://developer.cisco.com/meraki/api-v1/#!create-ztr-intent

                - organizationId (string): Organization ID
                - name (string): Required caller-provided display name of the intent.
                - endpointsA (array): Non-empty endpoint selections for side A. At most one entry can use
        `endpointAType=tags`.
                - endpointsB (array): Non-empty endpoint selections for side B. At most one entry can use
        `endpointBType=tags`.
                - description (string): Optional caller-provided explanation of the intent's purpose.
                - enabled (boolean): Whether to start asynchronous realization after creation. Omission
        defaults to `true`; `false` stores a `DISABLED` intent and skips the
        enabled-only Meraki-to-Meraki topology check.
                - rule (string): Rule selection for the intent.

        - `ALLOW` — Default when omitted; contributes selected endpoint
          prefixes to allowed routing output.
        - `DENY` — Accepted, but contributes the same output as
          `ALLOW`, without a distinct deny or exclusion effect.

        The two values produce identical routing behavior.
        """

        kwargs.update(locals())

        if "rule" in kwargs:
            options = ["ALLOW", "DENY"]
            assert kwargs["rule"] in options, f'''"rule" cannot be "{kwargs["rule"]}", & must be set to one of: {options}'''

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/mcf/ztrIntents"

        body_params = [
            "name",
            "description",
            "enabled",
            "rule",
            "endpointsA",
            "endpointsB",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "batch",
            "body": payload,
        }
        return action

    def updateZtrIntent(
        self,
        organizationId: str,
        ztrIntentId: str,
        name: str,
        enabled: bool,
        rule: str,
        endpointsA: list,
        endpointsB: list,
        **kwargs,
    ):
        """
                **Replaces an organization-scoped intent's mutable fields. Routing changes
        set enabled intents to `PENDING` or disabled intents to `DISABLED` and
        request asynchronous reconciliation, including routing cleanup on disable.
        Metadata-only edits preserve lifecycle status. Unchanged selections,
        reordered endpoints, and equivalent VPC/Site aliases do not trigger
        reconciliation. Acceptance does not confirm reconciliation has begun or
        routing cleanup is complete; track status with get or list. Intents in
        `PENDING_DELETE` or `DELETED_FAILED` cannot be updated.**
                https://developer.cisco.com/meraki/api-v1/#!update-ztr-intent

                - organizationId (string): Organization ID
                - ztrIntentId (string): Ztr intent ID
                - name (string): Non-empty display name of the intent.
                - enabled (boolean): Required enabled state. `true` includes the intent in routing;
        `false` excludes it and routing changes request cleanup.
                - rule (string): Required routing rule.

        - `ALLOW` — Allows selected endpoint prefixes.
        - `DENY` — Currently produces the same routing output as `ALLOW`.
                - endpointsA (array): Non-empty replacement of side A; at most one tag selector. Ordering does not affect routing.
                - endpointsB (array): Non-empty replacement of side B; at most one tag selector. Ordering does not affect routing.
                - description (string): Intent explanation; omission or null clears it, while an empty string is stored as given.
        """

        kwargs.update(locals())

        if "rule" in kwargs:
            options = ["ALLOW", "DENY"]
            assert kwargs["rule"] in options, f'''"rule" cannot be "{kwargs["rule"]}", & must be set to one of: {options}'''

        organizationId = urllib.parse.quote(organizationId, safe="")
        ztrIntentId = urllib.parse.quote(ztrIntentId, safe="")
        resource = f"/organizations/{organizationId}/mcf/ztrIntents/{ztrIntentId}"

        body_params = [
            "name",
            "description",
            "enabled",
            "rule",
            "endpointsA",
            "endpointsB",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "batch",
            "body": payload,
        }
        return action

    def deleteZtrIntent(self, organizationId: str, ztrIntentId: str):
        """
                **Transitions the organization-scoped intent to `PENDING_DELETE` and then
        requests asynchronous reconciliation that removes its routing
        contribution. A successful response records the deletion state but does
        not guarantee that reconciliation has begun. The intent is deleted only
        after successful reconciliation; reconciliation failures leave a
        `DELETED_FAILED` intent that remains excluded from realization.**
                https://developer.cisco.com/meraki/api-v1/#!delete-ztr-intent

                - organizationId (string): Organization ID
                - ztrIntentId (string): Ztr intent ID
        """

        organizationId = urllib.parse.quote(organizationId, safe="")
        ztrIntentId = urllib.parse.quote(ztrIntentId, safe="")
        resource = f"/organizations/{organizationId}/mcf/ztrIntents/{ztrIntentId}"

        action = {
            "resource": resource,
            "operation": "batch",
        }
        return action

    def createOrganizationNetwork(self, organizationId: str, name: str, productTypes: list, **kwargs):
        """
                **Create a network. The details field can select the operating system for a new appliance network. When cloning, the source operating system is preserved. The native example clones an existing IOS XE appliance; details does not override its operating system.

        Additional creation examples without cloning:

        Combined network request:
        {"name":"Combined example","productTypes":["appliance","wireless"],"timeZone":"America/Los_Angeles","notes":"Example","details":[{"productType":"appliance","name":"operating system","value":"IOS XE"}]}
        Combined network response (201):
        {"id":"L_24329158","organizationId":"2930418","name":"Combined example","productTypes":["appliance","wireless"],"timeZone":"America/Los_Angeles","tags":[],"notes":"Example","url":"https://n1.meraki.com//n//manage/nodes/list","isBoundToConfigTemplate":false,"details":null}

        Wireless-only request (details is ignored):
        {"name":"Wireless example","productTypes":["wireless"],"timeZone":"America/Los_Angeles","notes":"Example","details":[{"productType":"appliance","name":"operating system","value":"IOS XE"}]}
        Wireless-only response (201):
        {"id":"N_24329159","organizationId":"2930418","name":"Wireless example","productTypes":["wireless"],"timeZone":"America/Los_Angeles","tags":[],"notes":"Example","url":"https://n1.meraki.com//n//manage/nodes/list","isBoundToConfigTemplate":false,"details":null}**
                https://developer.cisco.com/meraki/api-v1/#!create-organization-network

                - organizationId (string): Organization ID
                - name (string): The name of the new network
                - productTypes (array): The product type(s) of the new network. If more than one type is included, the network will be a combined network.
                - tags (array): A list of tags to be applied to the network
                - timeZone (string): The timezone of the network. For a list of allowed timezones, please see the 'TZ' column in the table in <a target='_blank' href='https://en.wikipedia.org/wiki/List_of_tz_database_time_zones'>this article.</a>
                - copyFromNetworkId (string): The ID of the network to copy configuration from. Other provided parameters will override the copied configuration, except type which must match this network's type exactly. The details field does not override the copied operating system.
                - notes (string): Add any notes or additional information about this network here.
                - details (array): Appliance operating system selections. Omission, null and [] use the default appliance operating system. Ignored when productTypes excludes appliance or copyFromNetworkId is supplied. With appliance requested, entries are validated: one per requested product type, up to 10 entries. Ignored arrays have no field-specific size limit.
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/networks"

        body_params = [
            "name",
            "productTypes",
            "tags",
            "timeZone",
            "copyFromNetworkId",
            "notes",
            "details",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def combineOrganizationNetworks(self, organizationId: str, name: str, networkIds: list, **kwargs):
        """
        **Combine multiple networks into a single network**
        https://developer.cisco.com/meraki/api-v1/#!combine-organization-networks

        - organizationId (string): Organization ID
        - name (string): The name of the combined network
        - networkIds (array): A list of the network IDs that will be combined. If an ID of a combined network is included in this list, the other networks in the list will be grouped into that network
        - enrollmentString (string): A unique identifier which can be used for device enrollment or easy access through the Meraki SM Registration page or the Self Service Portal. Please note that changing this field may cause existing bookmarks to break. All networks that are part of this combined network will have their enrollment string appended by '-network_type'. If left empty, all exisitng enrollment strings will be deleted.
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/networks/combine"

        body_params = [
            "name",
            "networkIds",
            "enrollmentString",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "combine",
            "body": payload,
        }
        return action

    def createOrganizationNetworksGroup(self, organizationId: str, name: str, **kwargs):
        """
        **Create a network group**
        https://developer.cisco.com/meraki/api-v1/#!create-organization-networks-group

        - organizationId (string): Organization ID
        - name (string): The name of the network group
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/networks/groups"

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

    def updateOrganizationNetworksGroup(self, organizationId: str, groupId: str, name: str, **kwargs):
        """
        **Update a network group**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-networks-group

        - organizationId (string): Organization ID
        - groupId (string): Group ID
        - name (string): The new name of the network group
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        groupId = urllib.parse.quote(groupId, safe="")
        resource = f"/organizations/{organizationId}/networks/groups/{groupId}"

        body_params = [
            "name",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def deleteOrganizationNetworksGroup(self, organizationId: str, groupId: str):
        """
        **Delete a network group**
        https://developer.cisco.com/meraki/api-v1/#!delete-organization-networks-group

        - organizationId (string): Organization ID
        - groupId (string): Group ID
        """

        organizationId = urllib.parse.quote(organizationId, safe="")
        groupId = urllib.parse.quote(groupId, safe="")
        resource = f"/organizations/{organizationId}/networks/groups/{groupId}"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def bulkOrganizationNetworksGroupAssign(self, organizationId: str, groupId: str, networkIds: list, **kwargs):
        """
        **Add networks to a network group**
        https://developer.cisco.com/meraki/api-v1/#!bulk-organization-networks-group-assign

        - organizationId (string): Organization ID
        - groupId (string): Group ID
        - networkIds (array): A list of network IDs to add to the network group
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        groupId = urllib.parse.quote(groupId, safe="")
        resource = f"/organizations/{organizationId}/networks/groups/{groupId}/bulkAssign"

        body_params = [
            "networkIds",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "bulk_assign",
            "body": payload,
        }
        return action

    def bulkOrganizationNetworksGroupUnassign(self, organizationId: str, groupId: str, networkIds: list, **kwargs):
        """
        **Remove networks from a network group**
        https://developer.cisco.com/meraki/api-v1/#!bulk-organization-networks-group-unassign

        - organizationId (string): Organization ID
        - groupId (string): Group ID
        - networkIds (array): A list of network IDs to remove from the network group
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        groupId = urllib.parse.quote(groupId, safe="")
        resource = f"/organizations/{organizationId}/networks/groups/{groupId}/bulkUnassign"

        body_params = [
            "networkIds",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "bulk_unassign",
            "body": payload,
        }
        return action

    def createOrganizationNetworkImport(self, organizationId: str, source: dict, network: dict, **kwargs):
        """
                **Queue a network import with device overrides in this organization.

        ### Processing and configuration sources

        An accepted request creates an asynchronous import job for one destination network.
        All devices in the request are components of that import and share its overall outcome.
        The job resolves or promotes device serials before creating or selecting the destination network.
        It then adds devices and applies the different configuration overrides supplied for each device.
        The job looks up the destination by network.name within the organization.
        It checks both combined networks and single-product networks.
        A combined network groups networks for different product types under one network name.
        A single-product network supports one product type.
        If both match, the import fails with Conflicting destinations for bulk import.
        An existing single-product network can be reused for devices of the same product type without replacing its network configuration.
        Device serials do not have to be claimed into the organization inventory before this request.

        For a newly created destination, source.type selects the initial configuration:

        - clone makes a one-time copy of configuration from source.network.id.
        - bind creates a persistent association with source.template.id so the network inherits the template configuration.
        - default uses default network configuration and accepts neither source.network nor source.template.

        Use GET /organizations/{organizationId}/networks/imports/sources to list network clone sources and template bind sources.

        ### Overrides and limits

        Each device can include its own geolocation, tags, note, and uplink overrides.
        Omitted optional device name, note, and VLAN fields supply no corresponding overrides.
        Omitted or empty network tags, device tags, and DNS address arrays supply no corresponding overrides.
        Empty arrays do not request that existing settings be cleared.
        Omitting uplink.addressing supplies no static IPv4 or DNS overrides and does not request a switch to DHCP.
        A request can include at most 1000 devices per network, 100 tags per network or device, and 2 nameservers per device.

        ### Completion

        The 201 response always returns status queued. It confirms queueing, not completed network creation.
        Poll the returned URL to observe queued, running, complete, or failed import statuses.
        If a serial cannot be found, promoted, or claimed, the import reports the failure in its status.
        The polling response contains import-level errors as strings, with an empty array when no failure messages are available.
        It reports one overall import status and does not provide per-device outcomes or rollback confirmation.

        When used in an Action Batch, successful completion of this action confirms only that the import was queued.
        Network creation can still be running or fail later. Poll the import separately.

        ### Failure recovery and resubmission

        Device lookup or promotion occurs before the transaction for destination network and device configuration changes.
        That transaction does not cover the preceding device preparation.
        During the transaction stage, the job retries database deadlocks up to 5 times.
        The import fails when it exhausts these retries or encounters another exception in that stage.
        During new-network creation, argument, invalid-record, and user-facing errors trigger an attempt to remove the new network if available.
        This cleanup handler does not cover later device assignment or configuration errors.
        Remote device claims are sent sequentially before the local transaction commits and are not automatically undone by a local rollback.
        A failed import does not guarantee that all stages or device claims were rolled back.
        Device preparation or remote claim effects can remain after failure.
        Check the current organization inventory, destination network membership, and device configuration before recovery or resubmission.

        On background job service startup, imports left running are requeued with the same importId.
        Processing starts again from the beginning, without a per-device resume checkpoint.
        This restart recovery does not select imports already marked failed.
        Continue polling the original import while it is queued or running instead of submitting another request.

        HTTP 400 request-validation errors reject the request before an import is queued.
        Correct the reported input errors before submitting again.
        Each accepted submission queues a separate job. Repeated submissions are not deduplicated.
        A repeated attempt applies the supplied device overrides again, including when an existing destination network is reused.
        If a response is lost, do not assume that the job was not queued or that resubmission is safe.
        Check existing import statuses and destination state before deciding whether to submit again.
        The polling response does not identify the failure stage or confirm that resubmission is safe.

        Standard error responses use an errors string array body with at most 100 messages. 400 is returned for invalid request parameters, 403 when the caller cannot create networks in the organization, 404 when the organization is not found or inaccessible, and 429 when rate limits are exceeded.

        ### HTTP 400 examples

        A device note longer than 255 characters returns HTTP 400:

        ```json
        {
          "errors": [
            "network.devices[0].note must be 255 characters or fewer"
          ]
        }
        ```

        For source.type clone, omit source.template.id. Including it returns HTTP 400:

        ```json
        {
          "errors": [
            "source.template.id is not allowed when source.type is clone"
          ]
        }
        ```

        ### Clone request

        ```json
        {
          "source": {"type": "clone", "network": {"id": "N_123"}},
          "network": {
            "name": "Store 1",
            "devices": [{"serial": "QXXX-XXXX-XXXS"}]
          }
        }
        ```

        ### Bind request

        This example also shows empty arrays that supply no tag or DNS overrides.
        The configuration templates feature is required for bind.

        ```json
        {
          "source": {"type": "bind", "template": {"id": "N_456"}},
          "network": {
            "name": "Store 2",
            "tags": [],
            "devices": [{
              "serial": "QXXX-XXXX-XXXS",
              "tags": [],
              "uplink": {"addressing": {"nameservers": {"addresses": []}}}
            }]
          }
        }
        ```

        ### Default request

        ```json
        {
          "source": {"type": "default"},
          "network": {
            "name": "Store 3",
            "devices": [{"serial": "QXXX-XXXX-XXXS"}]
          }
        }
        ```

        ### Shared 201 response

        The requests above are alternatives. All three source modes return this queued response shape.

        ```json
        {
          "importId": "12345",
          "status": "queued",
          "url": "/api/v1/organizations/123/networks/imports/statuses?importIds[]=12345"
        }
        ```
        **
                https://developer.cisco.com/meraki/api-v1/#!create-organization-network-import

                - organizationId (string): Organization ID
                - source (object): Configuration source for a newly created destination network. clone makes a one-time copy from an existing network. bind creates a persistent template association so the network inherits template configuration. default uses default network configuration.
                - network (object): Network to create.
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/networks/imports"

        body_params = [
            "source",
            "network",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def deleteOrganizationOpenRoamingCertificate(self, organizationId: str, id: str):
        """
        **Delete an open roaming certificate.**
        https://developer.cisco.com/meraki/api-v1/#!delete-organization-open-roaming-certificate

        - organizationId (string): Organization ID
        - id (string): ID
        """

        organizationId = urllib.parse.quote(organizationId, safe="")
        id = urllib.parse.quote(id, safe="")
        resource = f"/organizations/{organizationId}/openRoaming/certificates/{id}"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def createOrganizationPoliciesGlobalFirewallRuleset(self, organizationId: str, name: str, **kwargs):
        """
        **Create an Organization-Wide Policy Firewall Ruleset**
        https://developer.cisco.com/meraki/api-v1/#!create-organization-policies-global-firewall-ruleset

        - organizationId (string): Organization ID
        - name (string): Name of the firewall ruleset
        - description (string): Description of the firewall ruleset
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/policies/global/firewall/rulesets"

        body_params = [
            "name",
            "description",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def createOrganizationPoliciesGlobalFirewallRulesetsRule(
        self, organizationId: str, name: str, rulesetId: str, policy: str, sources: dict, destinations: dict, **kwargs
    ):
        """
        **Create an Organization-Wide Policy Firewall Rule**
        https://developer.cisco.com/meraki/api-v1/#!create-organization-policies-global-firewall-rulesets-rule

        - organizationId (string): Organization ID
        - name (string): Name of the firewall rule
        - rulesetId (string): Firewall ruleset ID to associate the rule with
        - policy (string): Rule policy - allow or deny traffic
        - sources (object): Source traffic criteria. Each source or destination bloc is capped separately per rule at 100 total segment values. The count is segments_values_count: the sum of all values across every segment type in that bloc. Ports use a separate cap of 100.
        - destinations (object): Destination traffic criteria. Each source or destination bloc is capped separately per rule at 100 total segment values. The count is segments_values_count: the sum of all values across every segment type in that bloc. Ports use a separate cap of 100.
        - enabled (boolean): Whether the rule is enabled
        - priority (integer): Rule priority (lower numbers = higher priority)
        - description (string): Description of the firewall rule
        - logging (object): Logging settings for the rule
        """

        kwargs.update(locals())

        if "policy" in kwargs:
            options = ["allow", "deny"]
            assert kwargs["policy"] in options, (
                f'''"policy" cannot be "{kwargs["policy"]}", & must be set to one of: {options}'''
            )

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/policies/global/firewall/rulesets/rules"

        body_params = [
            "name",
            "rulesetId",
            "policy",
            "enabled",
            "priority",
            "description",
            "logging",
            "sources",
            "destinations",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def deleteOrganizationPoliciesGlobalFirewallRulesetsRule(self, organizationId: str, ruleId: str):
        """
        **Delete an Organization-Wide Policy Firewall Rule**
        https://developer.cisco.com/meraki/api-v1/#!delete-organization-policies-global-firewall-rulesets-rule

        - organizationId (string): Organization ID
        - ruleId (string): Rule ID
        """

        organizationId = urllib.parse.quote(organizationId, safe="")
        ruleId = urllib.parse.quote(ruleId, safe="")
        resource = f"/organizations/{organizationId}/policies/global/firewall/rulesets/rules/{ruleId}"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def updateOrganizationPoliciesGlobalFirewallRulesetsRule(self, organizationId: str, ruleId: str, **kwargs):
        """
        **Update an Organization-Wide Policy Firewall Rule**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-policies-global-firewall-rulesets-rule

        - organizationId (string): Organization ID
        - ruleId (string): Rule ID
        - name (string): Name of the firewall rule
        - rulesetId (string): Firewall ruleset ID to associate the rule with
        - policy (string): Rule policy - allow or deny traffic
        - enabled (boolean): Whether the rule is enabled
        - priority (integer): Rule priority (lower numbers = higher priority)
        - description (string): Description of the firewall rule
        - logging (object): Logging settings for the rule
        - sources (object): Source traffic criteria. Each source or destination bloc is capped separately per rule at 100 total segment values. The count is segments_values_count: the sum of all values across every segment type in that bloc. Ports use a separate cap of 100.
        - destinations (object): Destination traffic criteria. Each source or destination bloc is capped separately per rule at 100 total segment values. The count is segments_values_count: the sum of all values across every segment type in that bloc. Ports use a separate cap of 100.
        """

        kwargs.update(locals())

        if "policy" in kwargs:
            options = ["allow", "deny"]
            assert kwargs["policy"] in options, (
                f'''"policy" cannot be "{kwargs["policy"]}", & must be set to one of: {options}'''
            )

        organizationId = urllib.parse.quote(organizationId, safe="")
        ruleId = urllib.parse.quote(ruleId, safe="")
        resource = f"/organizations/{organizationId}/policies/global/firewall/rulesets/rules/{ruleId}"

        body_params = [
            "name",
            "rulesetId",
            "policy",
            "enabled",
            "priority",
            "description",
            "logging",
            "sources",
            "destinations",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def updateOrganizationPoliciesGlobalFirewallRuleset(self, organizationId: str, rulesetId: str, **kwargs):
        """
        **Update an Organization-Wide Policy Firewall Ruleset**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-policies-global-firewall-ruleset

        - organizationId (string): Organization ID
        - rulesetId (string): Ruleset ID
        - name (string): Name of the firewall ruleset
        - description (string): Description of the firewall ruleset
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        rulesetId = urllib.parse.quote(rulesetId, safe="")
        resource = f"/organizations/{organizationId}/policies/global/firewall/rulesets/{rulesetId}"

        body_params = [
            "name",
            "description",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def deleteOrganizationPoliciesGlobalFirewallRuleset(self, organizationId: str, rulesetId: str):
        """
        **Delete an Organization-Wide Policy Firewall Ruleset**
        https://developer.cisco.com/meraki/api-v1/#!delete-organization-policies-global-firewall-ruleset

        - organizationId (string): Organization ID
        - rulesetId (string): Ruleset ID
        """

        organizationId = urllib.parse.quote(organizationId, safe="")
        rulesetId = urllib.parse.quote(rulesetId, safe="")
        resource = f"/organizations/{organizationId}/policies/global/firewall/rulesets/{rulesetId}"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def createOrganizationPoliciesGlobalGroupPolicy(self, organizationId: str, name: str, **kwargs):
        """
        **Create an Organization-Wide Policy**
        https://developer.cisco.com/meraki/api-v1/#!create-organization-policies-global-group-policy

        - organizationId (string): Organization ID
        - name (string): Name of the policy
        - description (string): Description of the policy
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/policies/global/group/policies"

        body_params = [
            "name",
            "description",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def assignOrganizationPoliciesGlobalGroupPoliciesAdaptivePolicyGroups(
        self, organizationId: str, policy: dict, adaptivePolicyGroups: list, **kwargs
    ):
        """
        **Assign adaptive policy groups to a policy**
        https://developer.cisco.com/meraki/api-v1/#!assign-organization-policies-global-group-policies-adaptive-policy-groups

        - organizationId (string): Organization ID
        - policy (object): Policy to assign adaptive policy groups to
        - adaptivePolicyGroups (array): Adaptive policy groups to assign
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/policies/global/group/policies/adaptivePolicyGroups/assign"

        body_params = [
            "policy",
            "adaptivePolicyGroups",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "assign",
            "body": payload,
        }
        return action

    def removeOrganizationPoliciesGlobalGroupPoliciesAdaptivePolicyGroups(
        self, organizationId: str, policy: dict, adaptivePolicyGroups: list, **kwargs
    ):
        """
        **Remove adaptive policy groups from a policy**
        https://developer.cisco.com/meraki/api-v1/#!remove-organization-policies-global-group-policies-adaptive-policy-groups

        - organizationId (string): Organization ID
        - policy (object): Policy to remove adaptive policy groups from
        - adaptivePolicyGroups (array): Adaptive policy groups to remove
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/policies/global/group/policies/adaptivePolicyGroups/remove"

        body_params = [
            "policy",
            "adaptivePolicyGroups",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "remove",
            "body": payload,
        }
        return action

    def createOrganizationPoliciesGlobalGroupPoliciesFirewallRulesetsAssignment(
        self, organizationId: str, rulesetId: str, policyId: str, **kwargs
    ):
        """
        **Create an Organization-Wide Policy Ruleset Assignment**
        https://developer.cisco.com/meraki/api-v1/#!create-organization-policies-global-group-policies-firewall-rulesets-assignment

        - organizationId (string): Organization ID
        - rulesetId (string): ID of the ruleset to assign
        - policyId (string): ID of the policy to assign the ruleset to
        - priority (integer): Priority of the ruleset assignment (lower numbers = higher priority)
        - staged (boolean): Stage an assignment without applying it immediately to the policy
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/policies/global/group/policies/firewall/rulesets/assignments"

        body_params = [
            "rulesetId",
            "policyId",
            "priority",
            "staged",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def commitOrganizationPoliciesGlobalGroupPoliciesFirewallRulesetsAssignments(
        self, organizationId: str, policy: dict, **kwargs
    ):
        """
        **Commit staged Organization-Wide Policy Ruleset Assignments**
        https://developer.cisco.com/meraki/api-v1/#!commit-organization-policies-global-group-policies-firewall-rulesets-assignments

        - organizationId (string): Organization ID
        - policy (object): Policy in which all staged rulesets will be committed
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/policies/global/group/policies/firewall/rulesets/assignments/commit"

        body_params = [
            "policy",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "commit",
            "body": payload,
        }
        return action

    def updateOrganizationPoliciesGlobalGroupPoliciesFirewallRulesetsAssignment(
        self, organizationId: str, assignmentId: str, **kwargs
    ):
        """
        **Update an Organization-Wide Policy Ruleset Assignment**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-policies-global-group-policies-firewall-rulesets-assignment

        - organizationId (string): Organization ID
        - assignmentId (string): Assignment ID
        - rulesetId (string): ID of the ruleset to assign
        - policyId (string): ID of the policy to assign the ruleset to
        - priority (integer): Priority of the ruleset assignment (lower numbers = higher priority)
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        assignmentId = urllib.parse.quote(assignmentId, safe="")
        resource = (
            f"/organizations/{organizationId}/policies/global/group/policies/firewall/rulesets/assignments/{assignmentId}"
        )

        body_params = [
            "rulesetId",
            "policyId",
            "priority",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def deleteOrganizationPoliciesGlobalGroupPoliciesFirewallRulesetsAssignment(self, organizationId: str, assignmentId: str):
        """
        **Delete an Organization-Wide Policy Ruleset Assignment**
        https://developer.cisco.com/meraki/api-v1/#!delete-organization-policies-global-group-policies-firewall-rulesets-assignment

        - organizationId (string): Organization ID
        - assignmentId (string): Assignment ID
        """

        organizationId = urllib.parse.quote(organizationId, safe="")
        assignmentId = urllib.parse.quote(assignmentId, safe="")
        resource = (
            f"/organizations/{organizationId}/policies/global/group/policies/firewall/rulesets/assignments/{assignmentId}"
        )

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def bulkOrganizationPoliciesGlobalGroupPoliciesNetworksAssignmentsAssign(
        self, organizationId: str, policy: dict, targets: list, **kwargs
    ):
        """
        **Assign Network Enforcement Targets to an Organization-Wide Policy**
        https://developer.cisco.com/meraki/api-v1/#!bulk-organization-policies-global-group-policies-networks-assignments-assign

        - organizationId (string): Organization ID
        - policy (object): Policy to assign network enforcement targets to
        - targets (array): Network enforcement targets to assign to the specified policy. Maximum 1000 per request.
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/policies/global/group/policies/networks/assignments/bulkAssign"

        body_params = [
            "policy",
            "targets",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "bulk_create",
            "body": payload,
        }
        return action

    def bulkOrganizationPoliciesGlobalGroupPoliciesNetworksAssignmentsDelete(
        self, organizationId: str, policy: dict, targets: list, **kwargs
    ):
        """
        **Remove Network Enforcement Targets from an Organization-Wide Policy**
        https://developer.cisco.com/meraki/api-v1/#!bulk-organization-policies-global-group-policies-networks-assignments-delete

        - organizationId (string): Organization ID
        - policy (object): Policy to remove network enforcement targets from
        - targets (array): Network enforcement targets to remove for the specified policy. Maximum 1000 per request.
        """

        kwargs = locals()

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/policies/global/group/policies/networks/assignments/bulkDelete"

        body_params = [
            "policy",
            "targets",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "bulk_delete",
            "body": payload,
        }
        return action

    def updateOrganizationPoliciesGlobalGroupPolicy(self, organizationId: str, policyId: str, **kwargs):
        """
        **Update an Organization-Wide Policy**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-policies-global-group-policy

        - organizationId (string): Organization ID
        - policyId (string): Policy ID
        - name (string): Name of the policy
        - description (string): Description of the policy
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        policyId = urllib.parse.quote(policyId, safe="")
        resource = f"/organizations/{organizationId}/policies/global/group/policies/{policyId}"

        body_params = [
            "name",
            "description",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def deleteOrganizationPoliciesGlobalGroupPolicy(self, organizationId: str, policyId: str):
        """
        **Delete an Organization-Wide Policy**
        https://developer.cisco.com/meraki/api-v1/#!delete-organization-policies-global-group-policy

        - organizationId (string): Organization ID
        - policyId (string): Policy ID
        """

        organizationId = urllib.parse.quote(organizationId, safe="")
        policyId = urllib.parse.quote(policyId, safe="")
        resource = f"/organizations/{organizationId}/policies/global/group/policies/{policyId}"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def createOrganizationPolicyObject(self, organizationId: str, name: str, category: str, type: str, **kwargs):
        """
        **Creates a new Policy Object. Note: type `ipAndMask` is deprecated; use `cidr`.**
        https://developer.cisco.com/meraki/api-v1/#!create-organization-policy-object

        - organizationId (string): Organization ID
        - name (string): Name of a policy object, unique within the organization (alphanumeric, space, dash, or underscore characters only)
        - category (string): Category of a policy object (one of: adaptivePolicy, network)
        - type (string): Type of a policy object (one of: adaptivePolicyIpv4Cidr, cidr, fqdn). DEPRECATED: `ipAndMask` is deprecated and will be removed in a future release. Use `cidr` instead.
        - cidr (string): CIDR Value of a policy object (e.g. 10.11.12.1/24")
        - fqdn (string): Fully qualified domain name of policy object (e.g. "example.com")
        - mask (string): Mask of a policy object (e.g. "255.255.0.0"). Used only with deprecated `type=ipAndMask`.
        - ip (string): IP Address of a policy object (e.g. "1.2.3.4"). Used only with deprecated `type=ipAndMask`.
        - groupIds (array): The IDs of policy object groups the policy object belongs to
        """

        kwargs.update(locals())

        if "type" in kwargs:
            options = ["adaptivePolicyIpv4Cidr", "cidr", "fqdn"]
            assert kwargs["type"] in options, f'''"type" cannot be "{kwargs["type"]}", & must be set to one of: {options}'''

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/policyObjects"

        body_params = [
            "name",
            "category",
            "type",
            "cidr",
            "fqdn",
            "mask",
            "ip",
            "groupIds",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def createOrganizationPolicyObjectsGroup(self, organizationId: str, name: str, **kwargs):
        """
        **Creates a new Policy Object Group.**
        https://developer.cisco.com/meraki/api-v1/#!create-organization-policy-objects-group

        - organizationId (string): Organization ID
        - name (string): A name for the group of network addresses, unique within the organization (alphanumeric, space, dash, or underscore characters only)
        - category (string): Category of a policy object group (one of: NetworkObjectGroup, GeoLocationGroup, PortObjectGroup, ApplicationGroup)
        - objectIds (array): A list of Policy Object ID's that this NetworkObjectGroup should be associated to (note: these ID's will replace the existing associated Policy Objects)
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/policyObjects/groups"

        body_params = [
            "name",
            "category",
            "objectIds",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def updateOrganizationPolicyObjectsGroup(self, organizationId: str, policyObjectGroupId: str, **kwargs):
        """
        **Updates a Policy Object Group.**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-policy-objects-group

        - organizationId (string): Organization ID
        - policyObjectGroupId (string): Policy object group ID
        - name (string): A name for the group of network addresses, unique within the organization (alphanumeric, space, dash, or underscore characters only)
        - objectIds (array): A list of Policy Object ID's that this NetworkObjectGroup should be associated to (note: these ID's will replace the existing associated Policy Objects)
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        policyObjectGroupId = urllib.parse.quote(policyObjectGroupId, safe="")
        resource = f"/organizations/{organizationId}/policyObjects/groups/{policyObjectGroupId}"

        body_params = [
            "name",
            "objectIds",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def deleteOrganizationPolicyObjectsGroup(self, organizationId: str, policyObjectGroupId: str):
        """
        **Deletes a Policy Object Group.**
        https://developer.cisco.com/meraki/api-v1/#!delete-organization-policy-objects-group

        - organizationId (string): Organization ID
        - policyObjectGroupId (string): Policy object group ID
        """

        organizationId = urllib.parse.quote(organizationId, safe="")
        policyObjectGroupId = urllib.parse.quote(policyObjectGroupId, safe="")
        resource = f"/organizations/{organizationId}/policyObjects/groups/{policyObjectGroupId}"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def updateOrganizationPolicyObject(self, organizationId: str, policyObjectId: str, **kwargs):
        """
        **Updates a Policy Object. Note: type `ipAndMask` is deprecated; use `cidr`.**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-policy-object

        - organizationId (string): Organization ID
        - policyObjectId (string): Policy object ID
        - name (string): Name of a policy object, unique within the organization (alphanumeric, space, dash, or underscore characters only)
        - cidr (string): CIDR Value of a policy object (e.g. 10.11.12.1/24")
        - fqdn (string): Fully qualified domain name of policy object (e.g. "example.com")
        - mask (string): Mask of a policy object (e.g. "255.255.0.0"). Used only with deprecated `type=ipAndMask`.
        - ip (string): IP Address of a policy object (e.g. "1.2.3.4"). Used only with deprecated `type=ipAndMask`.
        - groupIds (array): The IDs of policy object groups the policy object belongs to
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        policyObjectId = urllib.parse.quote(policyObjectId, safe="")
        resource = f"/organizations/{organizationId}/policyObjects/{policyObjectId}"

        body_params = [
            "name",
            "cidr",
            "fqdn",
            "mask",
            "ip",
            "groupIds",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def deleteOrganizationPolicyObject(self, organizationId: str, policyObjectId: str):
        """
        **Deletes a Policy Object.**
        https://developer.cisco.com/meraki/api-v1/#!delete-organization-policy-object

        - organizationId (string): Organization ID
        - policyObjectId (string): Policy object ID
        """

        organizationId = urllib.parse.quote(organizationId, safe="")
        policyObjectId = urllib.parse.quote(policyObjectId, safe="")
        resource = f"/organizations/{organizationId}/policyObjects/{policyObjectId}"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def createOrganizationRoutingVrf(self, organizationId: str, name: str, **kwargs):
        """
        **Add an organization-wide VRF (Virtual Routing and Forwarding)**
        https://developer.cisco.com/meraki/api-v1/#!create-organization-routing-vrf

        - organizationId (string): Organization ID
        - name (string): The name of the VRF. It must be unique within the organization, contain no whitespace, and contain at most 32 characters. 'Default' and 'Mgmt-vrf' are reserved names. The existing 'Default' VRF and system-managed 'Mgmt-vrf' VRF can be returned by the GET operation, but neither can be updated by the PUT operation.
        - description (string): The description of the VRF. It can contain at most 255 characters.
        - autoRd (boolean): Whether the VRF is auto RD
        - routeDistinguisher (string): RD (Route Distinguisher) for the VRF (Virtual Routing and Forwarding)
        - routeTargets (object): Import and export route targets for the VRF
        - appliance (object): This parameter is used to enable or disable the VRF on the WAN appliance
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/routing/vrfs"

        body_params = [
            "name",
            "description",
            "autoRd",
            "routeDistinguisher",
            "routeTargets",
            "appliance",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def updateOrganizationRoutingVrf(self, organizationId: str, vrfId: str, **kwargs):
        """
        **Update an organization-wide VRF (Virtual Routing and Forwarding). The 'default' VRF and system-managed 'Mgmt-vrf' can be returned by the GET operation, but neither can be updated.**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-routing-vrf

        - organizationId (string): Organization ID
        - vrfId (string): Vrf ID
        - name (string): The name of the VRF. It must be unique within the organization, contain no whitespace, and contain at most 32 characters. 'Default' and 'Mgmt-vrf' are reserved names. The existing 'Default' VRF and system-managed 'Mgmt-vrf' VRF can be returned by the GET operation, but neither can be updated by the PUT operation.
        - description (string): The description of the VRF. It can contain at most 255 characters.
        - autoRd (boolean): Whether the VRF is auto RD
        - routeDistinguisher (string): RD (Route Distinguisher) for the VRF (Virtual Routing and Forwarding)
        - routeTargets (object): Import and export route targets for the VRF
        - appliance (object): This parameter is used to enable or disable the VRF on the WAN appliance
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        vrfId = urllib.parse.quote(vrfId, safe="")
        resource = f"/organizations/{organizationId}/routing/vrfs/{vrfId}"

        body_params = [
            "name",
            "description",
            "autoRd",
            "routeDistinguisher",
            "routeTargets",
            "appliance",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def deleteOrganizationRoutingVrf(self, organizationId: str, vrfId: str):
        """
        **Delete a VRF (Virtual Routing and Forwarding) from an organization. The default VRF and Mgmt-vrf cannot be deleted. A VRF managed by a switch fabric cannot be deleted directly. A WAN appliance VRF cannot be deleted while a network configuration references it. Other restrictive resource references can also prevent deletion.**
        https://developer.cisco.com/meraki/api-v1/#!delete-organization-routing-vrf

        - organizationId (string): Organization ID
        - vrfId (string): Vrf ID
        """

        organizationId = urllib.parse.quote(organizationId, safe="")
        vrfId = urllib.parse.quote(vrfId, safe="")
        resource = f"/organizations/{organizationId}/routing/vrfs/{vrfId}"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def createOrganizationSamlIdp(self, organizationId: str, x509certSha1Fingerprint: str, **kwargs):
        """
        **Create a SAML IdP for your organization.**
        https://developer.cisco.com/meraki/api-v1/#!create-organization-saml-idp

        - organizationId (string): Organization ID
        - x509certSha1Fingerprint (string): Fingerprint (SHA1) of the SAML certificate provided by your Identity Provider (IdP). This will be used for encryption / validation.
        - ssoLoginUrl (string): Dashboard will redirect users to this URL to log in again when their sessions expire.
        - sloLogoutUrl (string): Dashboard will redirect users to this URL when they sign out.
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/saml/idps"

        body_params = [
            "x509certSha1Fingerprint",
            "ssoLoginUrl",
            "sloLogoutUrl",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def updateOrganizationSamlIdp(self, organizationId: str, idpId: str, **kwargs):
        """
        **Update a SAML IdP in your organization**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-saml-idp

        - organizationId (string): Organization ID
        - idpId (string): Idp ID
        - x509certSha1Fingerprint (string): Fingerprint (SHA1) of the SAML certificate provided by your Identity Provider (IdP). This will be used for encryption / validation.
        - ssoLoginUrl (string): Dashboard will redirect users to this URL to log in again when their sessions expire.
        - sloLogoutUrl (string): Dashboard will redirect users to this URL when they sign out.
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        idpId = urllib.parse.quote(idpId, safe="")
        resource = f"/organizations/{organizationId}/saml/idps/{idpId}"

        body_params = [
            "x509certSha1Fingerprint",
            "ssoLoginUrl",
            "sloLogoutUrl",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def deleteOrganizationSamlIdp(self, organizationId: str, idpId: str):
        """
        **Remove a SAML IdP in your organization.**
        https://developer.cisco.com/meraki/api-v1/#!delete-organization-saml-idp

        - organizationId (string): Organization ID
        - idpId (string): Idp ID
        """

        organizationId = urllib.parse.quote(organizationId, safe="")
        idpId = urllib.parse.quote(idpId, safe="")
        resource = f"/organizations/{organizationId}/saml/idps/{idpId}"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def deleteOrganizationSaseIntegration(self, organizationId: str, integrationId: str):
        """
        **Remove a Secure Access integration**
        https://developer.cisco.com/meraki/api-v1/#!delete-organization-sase-integration

        - organizationId (string): Organization ID
        - integrationId (string): Integration ID
        """

        organizationId = urllib.parse.quote(organizationId, safe="")
        integrationId = urllib.parse.quote(integrationId, safe="")
        resource = f"/organizations/{organizationId}/sase/integrations/{integrationId}"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def updateOrganizationSaseSite(self, organizationId: str, siteId: str, **kwargs):
        """
        **Update site routing with legacy default route enablement or an available spoke routing mode.**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-sase-site

        - organizationId (string): Organization ID
        - siteId (string): Site ID of the site to update
        - routing (object): Routing configuration for the site
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        siteId = urllib.parse.quote(siteId, safe="")
        resource = f"/organizations/{organizationId}/sase/sites/{siteId}"

        body_params = [
            "siteId",
            "routing",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def updateOrganizationSnmp(self, organizationId: str, **kwargs):
        """
        **Update the SNMP settings for an organization**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-snmp

        - organizationId (string): Organization ID
        - v2cEnabled (boolean): Boolean indicating whether SNMP version 2c is enabled for the organization.
        - v3Enabled (boolean): Boolean indicating whether SNMP version 3 is enabled for the organization.
        - v3AuthMode (string): The SNMP version 3 authentication mode. Can be one of 'SHA', 'MD5', 'SHA256', 'SHA384', or 'SHA512'. MD5 is not supported in the Cisco Meraki US Government Region.
        - v3AuthPass (string): The SNMP version 3 authentication password. Must be at least 8 characters if specified.
        - v3PrivMode (string): The SNMP version 3 privacy mode. Can be either 'DES' or 'AES128'.
        - v3PrivPass (string): The SNMP version 3 privacy password. Must be at least 8 characters if specified.
        - peerIps (array): The list of IPv4 addresses that are allowed to access the SNMP server.
        """

        kwargs.update(locals())

        if "v3AuthMode" in kwargs:
            options = ["MD5", "SHA", "SHA256", "SHA384", "SHA512"]
            assert kwargs["v3AuthMode"] in options, (
                f'''"v3AuthMode" cannot be "{kwargs["v3AuthMode"]}", & must be set to one of: {options}'''
            )
        if "v3PrivMode" in kwargs:
            options = ["AES128", "DES"]
            assert kwargs["v3PrivMode"] in options, (
                f'''"v3PrivMode" cannot be "{kwargs["v3PrivMode"]}", & must be set to one of: {options}'''
            )

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/snmp"

        body_params = [
            "v2cEnabled",
            "v3Enabled",
            "v3AuthMode",
            "v3AuthPass",
            "v3PrivMode",
            "v3PrivPass",
            "peerIps",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action

    def deleteOrganizationSplashAsset(self, organizationId: str, id: str):
        """
        **Delete a Splash Theme Asset**
        https://developer.cisco.com/meraki/api-v1/#!delete-organization-splash-asset

        - organizationId (string): Organization ID
        - id (string): ID
        """

        organizationId = urllib.parse.quote(organizationId, safe="")
        id = urllib.parse.quote(id, safe="")
        resource = f"/organizations/{organizationId}/splash/assets/{id}"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def createOrganizationSplashTheme(self, organizationId: str, **kwargs):
        """
        **Create a Splash Theme**
        https://developer.cisco.com/meraki/api-v1/#!create-organization-splash-theme

        - organizationId (string): Organization ID
        - name (string): theme name
        - baseTheme (string): base theme id
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/splash/themes"

        body_params = [
            "name",
            "baseTheme",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def deleteOrganizationSplashTheme(self, organizationId: str, id: str):
        """
        **Delete a Splash Theme**
        https://developer.cisco.com/meraki/api-v1/#!delete-organization-splash-theme

        - organizationId (string): Organization ID
        - id (string): ID
        """

        organizationId = urllib.parse.quote(organizationId, safe="")
        id = urllib.parse.quote(id, safe="")
        resource = f"/organizations/{organizationId}/splash/themes/{id}"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def createOrganizationSplashThemeAsset(self, organizationId: str, themeIdentifier: str, **kwargs):
        """
        **Create a Splash Theme Asset**
        https://developer.cisco.com/meraki/api-v1/#!create-organization-splash-theme-asset

        - organizationId (string): Organization ID
        - themeIdentifier (string): Theme identifier
        - name (string): File name. Will overwrite files with same name.
        - content (string): a file containing the asset content
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        themeIdentifier = urllib.parse.quote(themeIdentifier, safe="")
        resource = f"/organizations/{organizationId}/splash/themes/{themeIdentifier}/assets"

        body_params = [
            "name",
            "content",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def createOrganizationWebhooksPayloadTemplate(self, organizationId: str, name: str, **kwargs):
        """
        **Create a webhook payload template for an organization**
        https://developer.cisco.com/meraki/api-v1/#!create-organization-webhooks-payload-template

        - organizationId (string): Organization ID
        - name (string): The name of the new template
        - body (string): The liquid template used for the body of the webhook message. Either `body` or `bodyFile` must be specified.
        - headers (array): The liquid template used with the webhook headers.
        - bodyFile (string): A file containing liquid template used for the body of the webhook message. Either `body` or `bodyFile` must be specified.
        - headersFile (string): A file containing the liquid template used with the webhook headers.
        - sharing (object): Information on which entities have access to the template
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        resource = f"/organizations/{organizationId}/webhooks/payloadTemplates"

        body_params = [
            "name",
            "body",
            "headers",
            "bodyFile",
            "headersFile",
            "sharing",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "create",
            "body": payload,
        }
        return action

    def deleteOrganizationWebhooksPayloadTemplate(self, organizationId: str, payloadTemplateId: str):
        """
        **Destroy a webhook payload template for an organization. Does not work for included templates ('wpt_00001', 'wpt_00002', 'wpt_00003', 'wpt_00004', 'wpt_00005', 'wpt_00006', 'wpt_00007', 'wpt_00008' or 'wpt_00009')**
        https://developer.cisco.com/meraki/api-v1/#!delete-organization-webhooks-payload-template

        - organizationId (string): Organization ID
        - payloadTemplateId (string): Payload template ID
        """

        organizationId = urllib.parse.quote(organizationId, safe="")
        payloadTemplateId = urllib.parse.quote(payloadTemplateId, safe="")
        resource = f"/organizations/{organizationId}/webhooks/payloadTemplates/{payloadTemplateId}"

        action = {
            "resource": resource,
            "operation": "destroy",
        }
        return action

    def updateOrganizationWebhooksPayloadTemplate(self, organizationId: str, payloadTemplateId: str, **kwargs):
        """
        **Update a webhook payload template for an organization**
        https://developer.cisco.com/meraki/api-v1/#!update-organization-webhooks-payload-template

        - organizationId (string): Organization ID
        - payloadTemplateId (string): Payload template ID
        - name (string): The name of the template
        - body (string): The liquid template used for the body of the webhook message.
        - headers (array): The liquid template used with the webhook headers.
        - bodyFile (string): A file containing liquid template used for the body of the webhook message.
        - headersFile (string): A file containing the liquid template used with the webhook headers.
        - sharing (object): Information on which entities have access to the template
        """

        kwargs.update(locals())

        organizationId = urllib.parse.quote(organizationId, safe="")
        payloadTemplateId = urllib.parse.quote(payloadTemplateId, safe="")
        resource = f"/organizations/{organizationId}/webhooks/payloadTemplates/{payloadTemplateId}"

        body_params = [
            "name",
            "body",
            "headers",
            "bodyFile",
            "headersFile",
            "sharing",
        ]
        payload = {k.strip(): v for k, v in kwargs.items() if k.strip() in body_params}
        action = {
            "resource": resource,
            "operation": "update",
            "body": payload,
        }
        return action
