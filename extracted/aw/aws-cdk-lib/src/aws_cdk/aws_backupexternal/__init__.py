r'''
# AWS::BackupExternal Construct Library

<!--BEGIN STABILITY BANNER-->---


![cfn-resources: Stable](https://img.shields.io/badge/cfn--resources-stable-success.svg?style=for-the-badge)

> All classes with the `Cfn` prefix in this module ([CFN Resources](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_lib)) are always stable and safe to use.

---
<!--END STABILITY BANNER-->

This module is part of the [AWS Cloud Development Kit](https://github.com/aws/aws-cdk) project.

```python
import aws_cdk.aws_backupexternal as backupexternal
```

<!--BEGIN CFNONLY DISCLAIMER-->

There are no official hand-written ([L2](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_lib)) constructs for this service yet. Here are some suggestions on how to proceed:

* Search [Construct Hub for BackupExternal construct libraries](https://constructs.dev/search?q=backupexternal)
* Use the automatically generated [L1](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_l1_using) constructs, in the same way you would use [the CloudFormation AWS::BackupExternal resources](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/AWS_BackupExternal.html) directly.

<!--BEGIN CFNONLY DISCLAIMER-->

There are no hand-written ([L2](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_lib)) constructs for this service yet.
However, you can still use the automatically generated [L1](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_l1_using) constructs, and use this service exactly as you would using CloudFormation directly.

For more information on the resources and properties available for this service, see the [CloudFormation documentation for AWS::BackupExternal](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/AWS_BackupExternal.html).

(Read the [CDK Contributing Guide](https://github.com/aws/aws-cdk/blob/main/CONTRIBUTING.md) and submit an RFC if you are interested in contributing to this construct library.)

<!--END CFNONLY DISCLAIMER-->
'''
from __future__ import annotations

from pkgutil import extend_path
__path__ = extend_path(__path__, __name__)

import abc
import builtins
import datetime
import enum
import typing

import jsii
import publication
import typing_extensions

from jsii._type_checking import cached_type_hints, check_type


from .._jsii import *

class _LazyImport:
    def __init__(self, module_name: str) -> None:
        self._module_name = module_name
        self._module: typing.Any = None
    def __getattr__(self, name: str) -> typing.Any:
        if self._module is None:
            import importlib
            self._module = importlib.import_module(self._module_name)
        return getattr(self._module, name)

if typing.TYPE_CHECKING:

    import aws_cdk as _aws_cdk_0cae9daa
    import aws_cdk.interfaces.aws_backupexternal as _aws_backupexternal_efe12b82
    import constructs as _constructs_77d1e7e8
else:

    _aws_backupexternal_efe12b82 = _LazyImport("aws_cdk.interfaces.aws_backupexternal")
    _aws_cdk_0cae9daa = _LazyImport("aws_cdk")
    _constructs_77d1e7e8 = _LazyImport("constructs")


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_backupexternal_efe12b82.IApplianceRef, _aws_cdk_0cae9daa.ITaggableV2)
class CfnAppliance(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_backupexternal.CfnAppliance",
):
    '''Resource Type definition for AWS::BackupExternal::Appliance.

    An AWS Backup external appliance. Created in a PENDING state; it becomes AVAILABLE once its nodes are verified by AWS::BackupExternal::ApplianceNode resources.

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-backupexternal-appliance.html
    :cloudformationResource: AWS::BackupExternal::Appliance
    :exampleMetadata: fixture=_generated

    Example::

        from aws_cdk import CfnTag
        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_backupexternal as backupexternal
        
        cfn_appliance = backupexternal.CfnAppliance(self, "MyCfnAppliance",
            appliance_iam_role_arn="applianceIamRoleArn",
            appliance_name="applianceName",
            environment_type="environmentType",
            network_configuration=backupexternal.CfnAppliance.NetworkConfigurationProperty(
                subnet_gateway="subnetGateway",
                subnet_mask="subnetMask",
        
                # the properties below are optional
                dns_servers=["dnsServers"],
                domain_name="domainName",
                ntp_servers=["ntpServers"],
                search_domains=["searchDomains"]
            ),
            node_fault_tolerance=123,
        
            # the properties below are optional
            tags=[CfnTag(
                key="key",
                value="value"
            )]
        )
    '''

    def __init__(
        self,
        scope: "_constructs_77d1e7e8.Construct",
        id: builtins.str,
        *,
        appliance_iam_role_arn: builtins.str,
        appliance_name: builtins.str,
        environment_type: builtins.str,
        network_configuration: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnAppliance.NetworkConfigurationProperty", typing.Dict[builtins.str, typing.Any]]],
        node_fault_tolerance: jsii.Number,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Create a new ``AWS::BackupExternal::Appliance``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param appliance_iam_role_arn: The ARN of the IAM role the appliance assumes. Unlike NetworkConfiguration, a role change is applied synchronously and needs no stabilization.
        :param appliance_name: The name of the appliance.
        :param environment_type: The environment the appliance runs in.
        :param network_configuration: Network configuration for the appliance. Subnet-level settings are fixed at create time; DNS, NTP, and domain settings can be updated.
        :param node_fault_tolerance: The number of node failures the appliance can tolerate. Changing this value requires replacement, because the matching EC2 node instances are provisioned by separate stack resources.
        :param tags: The tags to associate with the appliance. Applied at create time and reconciled on update.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__d811e99adc98b61ac391d2fc628c1c1495834394bea466eb724b8b518d0b85ae)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnApplianceProps(
            appliance_iam_role_arn=appliance_iam_role_arn,
            appliance_name=appliance_name,
            environment_type=environment_type,
            network_configuration=network_configuration,
            node_fault_tolerance=node_fault_tolerance,
            tags=tags,
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="arnForAppliance")
    @builtins.classmethod
    def arn_for_appliance(
        cls,
        resource: "_aws_backupexternal_efe12b82.IApplianceRef",
    ) -> builtins.str:
        '''
        :param resource: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__4800d1895d55f712b2a67b68c9bb961f1abd3b9785d1542080890b3206cb70a0)
            check_type(argname="argument resource", value=resource, expected_type=type_hints["resource"])
        return typing.cast(builtins.str, jsii.sinvoke(cls, "arnForAppliance", [resource]))

    @jsii.member(jsii_name="isCfnAppliance")
    @builtins.classmethod
    def is_cfn_appliance(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnAppliance.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__23e3f94d8f5a10b80927eb7f0043364a1f22de58990d60ca5d320e07472b4a29)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnAppliance", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__a42a205c89b974203ad24ba5d23660a2c00e223a90edf37b5bba8cb1a657c9bb)
            check_type(argname="argument inspector", value=inspector, expected_type=type_hints["inspector"])
        return typing.cast(None, jsii.invoke(self, "inspect", [inspector]))

    @jsii.member(jsii_name="renderProperties")
    def _render_properties(
        self,
        props: typing.Mapping[builtins.str, typing.Any],
    ) -> typing.Mapping[builtins.str, typing.Any]:
        '''
        :param props: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__f71cfa1ce8c704e5a8a0fc35c8e918b2476bef8dfe5fea204c3ba41721398155)
            check_type(argname="argument props", value=props, expected_type=type_hints["props"])
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.invoke(self, "renderProperties", [props]))

    @jsii.python.classproperty
    @jsii.member(jsii_name="CFN_RESOURCE_TYPE_NAME")
    @builtins.classmethod
    def CFN_RESOURCE_TYPE_NAME(cls) -> builtins.str:
        '''The CloudFormation resource type name for this resource class.'''
        return typing.cast(builtins.str, jsii.sget(cls, "CFN_RESOURCE_TYPE_NAME"))

    @builtins.property
    @jsii.member(jsii_name="applianceRef")
    def appliance_ref(self) -> "_aws_backupexternal_efe12b82.ApplianceReference":
        '''A reference to a Appliance resource.'''
        return typing.cast("_aws_backupexternal_efe12b82.ApplianceReference", jsii.get(self, "applianceRef"))

    @builtins.property
    @jsii.member(jsii_name="attrApplianceArn")
    def attr_appliance_arn(self) -> builtins.str:
        '''The Amazon Resource Name (ARN) of the appliance.

        :cloudformationAttribute: ApplianceArn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrApplianceArn"))

    @builtins.property
    @jsii.member(jsii_name="attrApplianceId")
    def attr_appliance_id(self) -> builtins.str:
        '''The unique identifier of the appliance (the ID segment of the appliance ARN).

        :cloudformationAttribute: ApplianceId
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrApplianceId"))

    @builtins.property
    @jsii.member(jsii_name="attrApplianceManagementStatus")
    def attr_appliance_management_status(self) -> builtins.str:
        '''The management (lifecycle) status of the appliance.

        :cloudformationAttribute: ApplianceManagementStatus
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrApplianceManagementStatus"))

    @builtins.property
    @jsii.member(jsii_name="attrApplianceOperationMode")
    def attr_appliance_operation_mode(self) -> builtins.str:
        '''The operation mode of the appliance.

        :cloudformationAttribute: ApplianceOperationMode
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrApplianceOperationMode"))

    @builtins.property
    @jsii.member(jsii_name="attrCreatedAt")
    def attr_created_at(self) -> builtins.str:
        '''The time the appliance was created.

        :cloudformationAttribute: CreatedAt
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrCreatedAt"))

    @builtins.property
    @jsii.member(jsii_name="attrHealthStatus")
    def attr_health_status(self) -> builtins.str:
        '''The health status of the appliance.

        :cloudformationAttribute: HealthStatus
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrHealthStatus"))

    @builtins.property
    @jsii.member(jsii_name="attrPatchedAt")
    def attr_patched_at(self) -> builtins.str:
        '''The time the appliance software was last patched.

        Absent until the first patch.

        :cloudformationAttribute: PatchedAt
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrPatchedAt"))

    @builtins.property
    @jsii.member(jsii_name="attrSoftwareVersion")
    def attr_software_version(self) -> builtins.str:
        '''The appliance software version.

        Absent until the appliance reports one.

        :cloudformationAttribute: SoftwareVersion
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrSoftwareVersion"))

    @builtins.property
    @jsii.member(jsii_name="cdkTagManager")
    def cdk_tag_manager(self) -> "_aws_cdk_0cae9daa.TagManager":
        '''Tag Manager which manages the tags for this resource.'''
        return typing.cast("_aws_cdk_0cae9daa.TagManager", jsii.get(self, "cdkTagManager"))

    @builtins.property
    @jsii.member(jsii_name="cfnProperties")
    def _cfn_properties(self) -> typing.Mapping[builtins.str, typing.Any]:
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.get(self, "cfnProperties"))

    @builtins.property
    @jsii.member(jsii_name="cfnPropertyNames")
    def _cfn_property_names(self) -> typing.Mapping[builtins.str, builtins.str]:
        return typing.cast(typing.Mapping[builtins.str, builtins.str], jsii.get(self, "cfnPropertyNames"))

    @builtins.property
    @jsii.member(jsii_name="applianceIamRoleArn")
    def appliance_iam_role_arn(self) -> builtins.str:
        '''The ARN of the IAM role the appliance assumes.'''
        return typing.cast(builtins.str, jsii.get(self, "applianceIamRoleArn"))

    @appliance_iam_role_arn.setter
    def appliance_iam_role_arn(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__63297d30a5c27cb4d812ee5fb94f811915df56d0e08ccd8baa8475f269afbb71)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "applianceIamRoleArn", value)

    @builtins.property
    @jsii.member(jsii_name="applianceName")
    def appliance_name(self) -> builtins.str:
        '''The name of the appliance.'''
        return typing.cast(builtins.str, jsii.get(self, "applianceName"))

    @appliance_name.setter
    def appliance_name(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__a65f79676d29547da30fc07acedd34c79a866f9ff1730c2f173c4d2b60d64481)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "applianceName", value)

    @builtins.property
    @jsii.member(jsii_name="environmentType")
    def environment_type(self) -> builtins.str:
        '''The environment the appliance runs in.'''
        return typing.cast(builtins.str, jsii.get(self, "environmentType"))

    @environment_type.setter
    def environment_type(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__f148c83e7d1fc844f690e810c341b135cf98c4cc78221433fd36984cc735590a)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "environmentType", value)

    @builtins.property
    @jsii.member(jsii_name="networkConfiguration")
    def network_configuration(
        self,
    ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAppliance.NetworkConfigurationProperty"]:
        '''Network configuration for the appliance.'''
        return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAppliance.NetworkConfigurationProperty"], jsii.get(self, "networkConfiguration"))

    @network_configuration.setter
    def network_configuration(
        self,
        value: typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAppliance.NetworkConfigurationProperty"],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__1c5bdcda5fbe9dfaa9a3706609345c65474d32eaf563df76a3c942f498ecc86f)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "networkConfiguration", value)

    @builtins.property
    @jsii.member(jsii_name="nodeFaultTolerance")
    def node_fault_tolerance(self) -> jsii.Number:
        '''The number of node failures the appliance can tolerate.'''
        return typing.cast(jsii.Number, jsii.get(self, "nodeFaultTolerance"))

    @node_fault_tolerance.setter
    def node_fault_tolerance(self, value: jsii.Number) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__2663ad03caa39af965974ab2e2848347ed2e8f46335193c6339f2834268220e3)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "nodeFaultTolerance", value)

    @builtins.property
    @jsii.member(jsii_name="tags")
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''The tags to associate with the appliance.'''
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], jsii.get(self, "tags"))

    @tags.setter
    def tags(
        self,
        value: typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__690bb287ba180fe8128bca903aba86293cdd97570a87c409efc07c635682cdbb)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tags", value)

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_backupexternal.CfnAppliance.NetworkConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={
            "subnet_gateway": "subnetGateway",
            "subnet_mask": "subnetMask",
            "dns_servers": "dnsServers",
            "domain_name": "domainName",
            "ntp_servers": "ntpServers",
            "search_domains": "searchDomains",
        },
    )
    class NetworkConfigurationProperty:
        def __init__(
            self,
            *,
            subnet_gateway: builtins.str,
            subnet_mask: builtins.str,
            dns_servers: typing.Optional[typing.Sequence[builtins.str]] = None,
            domain_name: typing.Optional[builtins.str] = None,
            ntp_servers: typing.Optional[typing.Sequence[builtins.str]] = None,
            search_domains: typing.Optional[typing.Sequence[builtins.str]] = None,
        ) -> None:
            '''Network configuration for the appliance.

            Subnet-level settings are fixed at create time; DNS, NTP, and domain settings can be updated.

            :param subnet_gateway: The gateway of the subnet the appliance nodes are attached to. Set at create time and immutable.
            :param subnet_mask: The subnet mask of the subnet the appliance nodes are attached to. Set at create time and immutable.
            :param dns_servers: The DNS servers for the appliance.
            :param domain_name: The DNS domain name for the appliance.
            :param ntp_servers: The NTP servers for the appliance.
            :param search_domains: The DNS search domains for the appliance.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-appliance-networkconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_backupexternal as backupexternal
                
                network_configuration_property = backupexternal.CfnAppliance.NetworkConfigurationProperty(
                    subnet_gateway="subnetGateway",
                    subnet_mask="subnetMask",
                
                    # the properties below are optional
                    dns_servers=["dnsServers"],
                    domain_name="domainName",
                    ntp_servers=["ntpServers"],
                    search_domains=["searchDomains"]
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__dd6ac186fdd0dc8cbff77437117e35cac816be94b3cee0b45380c0972576d0c7)
                check_type(argname="argument subnet_gateway", value=subnet_gateway, expected_type=type_hints["subnet_gateway"])
                check_type(argname="argument subnet_mask", value=subnet_mask, expected_type=type_hints["subnet_mask"])
                check_type(argname="argument dns_servers", value=dns_servers, expected_type=type_hints["dns_servers"])
                check_type(argname="argument domain_name", value=domain_name, expected_type=type_hints["domain_name"])
                check_type(argname="argument ntp_servers", value=ntp_servers, expected_type=type_hints["ntp_servers"])
                check_type(argname="argument search_domains", value=search_domains, expected_type=type_hints["search_domains"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "subnet_gateway": subnet_gateway,
                "subnet_mask": subnet_mask,
            }
            if dns_servers is not None:
                self._values["dns_servers"] = dns_servers
            if domain_name is not None:
                self._values["domain_name"] = domain_name
            if ntp_servers is not None:
                self._values["ntp_servers"] = ntp_servers
            if search_domains is not None:
                self._values["search_domains"] = search_domains

        @builtins.property
        def subnet_gateway(self) -> builtins.str:
            '''The gateway of the subnet the appliance nodes are attached to.

            Set at create time and immutable.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-appliance-networkconfiguration.html#cfn-backupexternal-appliance-networkconfiguration-subnetgateway
            '''
            result = self._values.get("subnet_gateway")
            assert result is not None, "Required property 'subnet_gateway' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def subnet_mask(self) -> builtins.str:
            '''The subnet mask of the subnet the appliance nodes are attached to.

            Set at create time and immutable.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-appliance-networkconfiguration.html#cfn-backupexternal-appliance-networkconfiguration-subnetmask
            '''
            result = self._values.get("subnet_mask")
            assert result is not None, "Required property 'subnet_mask' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def dns_servers(self) -> typing.Optional[typing.List[builtins.str]]:
            '''The DNS servers for the appliance.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-appliance-networkconfiguration.html#cfn-backupexternal-appliance-networkconfiguration-dnsservers
            '''
            result = self._values.get("dns_servers")
            return typing.cast(typing.Optional[typing.List[builtins.str]], result)

        @builtins.property
        def domain_name(self) -> typing.Optional[builtins.str]:
            '''The DNS domain name for the appliance.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-appliance-networkconfiguration.html#cfn-backupexternal-appliance-networkconfiguration-domainname
            '''
            result = self._values.get("domain_name")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def ntp_servers(self) -> typing.Optional[typing.List[builtins.str]]:
            '''The NTP servers for the appliance.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-appliance-networkconfiguration.html#cfn-backupexternal-appliance-networkconfiguration-ntpservers
            '''
            result = self._values.get("ntp_servers")
            return typing.cast(typing.Optional[typing.List[builtins.str]], result)

        @builtins.property
        def search_domains(self) -> typing.Optional[typing.List[builtins.str]]:
            '''The DNS search domains for the appliance.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-appliance-networkconfiguration.html#cfn-backupexternal-appliance-networkconfiguration-searchdomains
            '''
            result = self._values.get("search_domains")
            return typing.cast(typing.Optional[typing.List[builtins.str]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "NetworkConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_backupexternal_efe12b82.IApplianceNodeRef, _aws_cdk_0cae9daa.ITaggableV2)
class CfnApplianceNode(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_backupexternal.CfnApplianceNode",
):
    '''Resource Type definition for AWS::BackupExternal::ApplianceNode.

    Membership of one cluster node in an AWS Backup external appliance. Takes the EC2 InstanceId of a node you have launched and verifies it into the appliance's cluster.

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-backupexternal-appliancenode.html
    :cloudformationResource: AWS::BackupExternal::ApplianceNode
    :exampleMetadata: fixture=_generated

    Example::

        from aws_cdk import CfnTag
        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_backupexternal as backupexternal
        
        cfn_appliance_node = backupexternal.CfnApplianceNode(self, "MyCfnApplianceNode",
            appliance_arn="applianceArn",
            instance_id="instanceId",
        
            # the properties below are optional
            tags=[CfnTag(
                key="key",
                value="value"
            )]
        )
    '''

    def __init__(
        self,
        scope: "_constructs_77d1e7e8.Construct",
        id: builtins.str,
        *,
        appliance_arn: builtins.str,
        instance_id: builtins.str,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Create a new ``AWS::BackupExternal::ApplianceNode``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param appliance_arn: The Amazon Resource Name (ARN) of the appliance whose cluster this node joins. Required to identify and operate on the node (GetNode/DeleteNode are scoped by appliance).
        :param instance_id: The ID of the EC2 instance that backs this node. Used only at create time to discover the service-generated node (by matching the instance's private IP); the service never stores or returns it.
        :param tags: The tags to associate with the node. A node has no create API of its own, so tags are applied once the node has been verified into the cluster rather than as part of a create call.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__afa4c626e4408218fee9f7a49efc87612bf142243992bd29c59e31db72967684)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnApplianceNodeProps(
            appliance_arn=appliance_arn, instance_id=instance_id, tags=tags
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="isCfnApplianceNode")
    @builtins.classmethod
    def is_cfn_appliance_node(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnApplianceNode.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__1c9d9636f6103a6e548b0e422bfbf8b1ff07f5ce054604ca798c83a88053ef0a)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnApplianceNode", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__4a5fdc1816e00edd6fee94f0086c961a2ba3b48b1360cb9152a0860b0267f413)
            check_type(argname="argument inspector", value=inspector, expected_type=type_hints["inspector"])
        return typing.cast(None, jsii.invoke(self, "inspect", [inspector]))

    @jsii.member(jsii_name="renderProperties")
    def _render_properties(
        self,
        props: typing.Mapping[builtins.str, typing.Any],
    ) -> typing.Mapping[builtins.str, typing.Any]:
        '''
        :param props: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__f54801b0d72dbc1500cad98f79a0b02c1308c87bc0027d316a21e9a309868808)
            check_type(argname="argument props", value=props, expected_type=type_hints["props"])
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.invoke(self, "renderProperties", [props]))

    @jsii.python.classproperty
    @jsii.member(jsii_name="CFN_RESOURCE_TYPE_NAME")
    @builtins.classmethod
    def CFN_RESOURCE_TYPE_NAME(cls) -> builtins.str:
        '''The CloudFormation resource type name for this resource class.'''
        return typing.cast(builtins.str, jsii.sget(cls, "CFN_RESOURCE_TYPE_NAME"))

    @builtins.property
    @jsii.member(jsii_name="applianceNodeRef")
    def appliance_node_ref(
        self,
    ) -> "_aws_backupexternal_efe12b82.ApplianceNodeReference":
        '''A reference to a ApplianceNode resource.'''
        return typing.cast("_aws_backupexternal_efe12b82.ApplianceNodeReference", jsii.get(self, "applianceNodeRef"))

    @builtins.property
    @jsii.member(jsii_name="attrCreatedAt")
    def attr_created_at(self) -> builtins.str:
        '''The time the node was created.

        :cloudformationAttribute: CreatedAt
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrCreatedAt"))

    @builtins.property
    @jsii.member(jsii_name="attrEnvironmentType")
    def attr_environment_type(self) -> builtins.str:
        '''The environment the node runs in.

        :cloudformationAttribute: EnvironmentType
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrEnvironmentType"))

    @builtins.property
    @jsii.member(jsii_name="attrHealthStatus")
    def attr_health_status(self) -> builtins.str:
        '''The health status of the node.

        :cloudformationAttribute: HealthStatus
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrHealthStatus"))

    @builtins.property
    @jsii.member(jsii_name="attrIpAddress")
    def attr_ip_address(self) -> builtins.str:
        '''The private IP address of the node, resolved live per call.

        May be absent shortly after the node boots.

        :cloudformationAttribute: IpAddress
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrIpAddress"))

    @builtins.property
    @jsii.member(jsii_name="attrNodeArn")
    def attr_node_arn(self) -> builtins.str:
        '''The Amazon Resource Name (ARN) of the node.

        Generated by the service when the instance self-registers; discovered by the create handler.

        :cloudformationAttribute: NodeArn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrNodeArn"))

    @builtins.property
    @jsii.member(jsii_name="attrNodeId")
    def attr_node_id(self) -> builtins.str:
        '''The unique identifier of the node (the ID segment of the node ARN).

        :cloudformationAttribute: NodeId
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrNodeId"))

    @builtins.property
    @jsii.member(jsii_name="attrNodeManagementStatus")
    def attr_node_management_status(self) -> builtins.str:
        '''The management (lifecycle) status of the node.

        :cloudformationAttribute: NodeManagementStatus
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrNodeManagementStatus"))

    @builtins.property
    @jsii.member(jsii_name="cdkTagManager")
    def cdk_tag_manager(self) -> "_aws_cdk_0cae9daa.TagManager":
        '''Tag Manager which manages the tags for this resource.'''
        return typing.cast("_aws_cdk_0cae9daa.TagManager", jsii.get(self, "cdkTagManager"))

    @builtins.property
    @jsii.member(jsii_name="cfnProperties")
    def _cfn_properties(self) -> typing.Mapping[builtins.str, typing.Any]:
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.get(self, "cfnProperties"))

    @builtins.property
    @jsii.member(jsii_name="cfnPropertyNames")
    def _cfn_property_names(self) -> typing.Mapping[builtins.str, builtins.str]:
        return typing.cast(typing.Mapping[builtins.str, builtins.str], jsii.get(self, "cfnPropertyNames"))

    @builtins.property
    @jsii.member(jsii_name="applianceArn")
    def appliance_arn(self) -> builtins.str:
        '''The Amazon Resource Name (ARN) of the appliance whose cluster this node joins.'''
        return typing.cast(builtins.str, jsii.get(self, "applianceArn"))

    @appliance_arn.setter
    def appliance_arn(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__eec67e825b44379b3f2e834731c3e4fed2531fb60a7621e4bf8416b2c495a66c)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "applianceArn", value)

    @builtins.property
    @jsii.member(jsii_name="instanceId")
    def instance_id(self) -> builtins.str:
        '''The ID of the EC2 instance that backs this node.'''
        return typing.cast(builtins.str, jsii.get(self, "instanceId"))

    @instance_id.setter
    def instance_id(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__95e6ec6b1ce70b2da6df26bb9cc2e64cde8886ccf02ae84e192a530b643cf655)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "instanceId", value)

    @builtins.property
    @jsii.member(jsii_name="tags")
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''The tags to associate with the node.'''
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], jsii.get(self, "tags"))

    @tags.setter
    def tags(
        self,
        value: typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__572b6a637293c44e90a891b23197ff79ea1bd24f52234287655192499f41d7ce)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tags", value)


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_backupexternal.CfnApplianceNodeProps",
    jsii_struct_bases=[],
    name_mapping={
        "appliance_arn": "applianceArn",
        "instance_id": "instanceId",
        "tags": "tags",
    },
)
class CfnApplianceNodeProps:
    def __init__(
        self,
        *,
        appliance_arn: builtins.str,
        instance_id: builtins.str,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Properties for defining a ``CfnApplianceNode``.

        :param appliance_arn: The Amazon Resource Name (ARN) of the appliance whose cluster this node joins. Required to identify and operate on the node (GetNode/DeleteNode are scoped by appliance).
        :param instance_id: The ID of the EC2 instance that backs this node. Used only at create time to discover the service-generated node (by matching the instance's private IP); the service never stores or returns it.
        :param tags: The tags to associate with the node. A node has no create API of its own, so tags are applied once the node has been verified into the cluster rather than as part of a create call.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-backupexternal-appliancenode.html
        :exampleMetadata: fixture=_generated

        Example::

            from aws_cdk import CfnTag
            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_backupexternal as backupexternal
            
            cfn_appliance_node_props = backupexternal.CfnApplianceNodeProps(
                appliance_arn="applianceArn",
                instance_id="instanceId",
            
                # the properties below are optional
                tags=[CfnTag(
                    key="key",
                    value="value"
                )]
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__eaa76a04996c8422cc96648285ee85e568cd1a91b80c45e27e9bb144e429a200)
            check_type(argname="argument appliance_arn", value=appliance_arn, expected_type=type_hints["appliance_arn"])
            check_type(argname="argument instance_id", value=instance_id, expected_type=type_hints["instance_id"])
            check_type(argname="argument tags", value=tags, expected_type=type_hints["tags"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "appliance_arn": appliance_arn,
            "instance_id": instance_id,
        }
        if tags is not None:
            self._values["tags"] = tags

    @builtins.property
    def appliance_arn(self) -> builtins.str:
        '''The Amazon Resource Name (ARN) of the appliance whose cluster this node joins.

        Required to identify and operate on the node (GetNode/DeleteNode are scoped by appliance).

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-backupexternal-appliancenode.html#cfn-backupexternal-appliancenode-appliancearn
        '''
        result = self._values.get("appliance_arn")
        assert result is not None, "Required property 'appliance_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def instance_id(self) -> builtins.str:
        '''The ID of the EC2 instance that backs this node.

        Used only at create time to discover the service-generated node (by matching the instance's private IP); the service never stores or returns it.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-backupexternal-appliancenode.html#cfn-backupexternal-appliancenode-instanceid
        '''
        result = self._values.get("instance_id")
        assert result is not None, "Required property 'instance_id' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''The tags to associate with the node.

        A node has no create API of its own, so tags are applied once the node has been verified into the cluster rather than as part of a create call.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-backupexternal-appliancenode.html#cfn-backupexternal-appliancenode-tags
        '''
        result = self._values.get("tags")
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnApplianceNodeProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_backupexternal.CfnApplianceProps",
    jsii_struct_bases=[],
    name_mapping={
        "appliance_iam_role_arn": "applianceIamRoleArn",
        "appliance_name": "applianceName",
        "environment_type": "environmentType",
        "network_configuration": "networkConfiguration",
        "node_fault_tolerance": "nodeFaultTolerance",
        "tags": "tags",
    },
)
class CfnApplianceProps:
    def __init__(
        self,
        *,
        appliance_iam_role_arn: builtins.str,
        appliance_name: builtins.str,
        environment_type: builtins.str,
        network_configuration: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnAppliance.NetworkConfigurationProperty", typing.Dict[builtins.str, typing.Any]]],
        node_fault_tolerance: jsii.Number,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Properties for defining a ``CfnAppliance``.

        :param appliance_iam_role_arn: The ARN of the IAM role the appliance assumes. Unlike NetworkConfiguration, a role change is applied synchronously and needs no stabilization.
        :param appliance_name: The name of the appliance.
        :param environment_type: The environment the appliance runs in.
        :param network_configuration: Network configuration for the appliance. Subnet-level settings are fixed at create time; DNS, NTP, and domain settings can be updated.
        :param node_fault_tolerance: The number of node failures the appliance can tolerate. Changing this value requires replacement, because the matching EC2 node instances are provisioned by separate stack resources.
        :param tags: The tags to associate with the appliance. Applied at create time and reconciled on update.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-backupexternal-appliance.html
        :exampleMetadata: fixture=_generated

        Example::

            from aws_cdk import CfnTag
            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_backupexternal as backupexternal
            
            cfn_appliance_props = backupexternal.CfnApplianceProps(
                appliance_iam_role_arn="applianceIamRoleArn",
                appliance_name="applianceName",
                environment_type="environmentType",
                network_configuration=backupexternal.CfnAppliance.NetworkConfigurationProperty(
                    subnet_gateway="subnetGateway",
                    subnet_mask="subnetMask",
            
                    # the properties below are optional
                    dns_servers=["dnsServers"],
                    domain_name="domainName",
                    ntp_servers=["ntpServers"],
                    search_domains=["searchDomains"]
                ),
                node_fault_tolerance=123,
            
                # the properties below are optional
                tags=[CfnTag(
                    key="key",
                    value="value"
                )]
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__6a8a34b8c300cdffa6a433247297ceffbf319e7a23c968ae7f26c49a091ae9aa)
            check_type(argname="argument appliance_iam_role_arn", value=appliance_iam_role_arn, expected_type=type_hints["appliance_iam_role_arn"])
            check_type(argname="argument appliance_name", value=appliance_name, expected_type=type_hints["appliance_name"])
            check_type(argname="argument environment_type", value=environment_type, expected_type=type_hints["environment_type"])
            check_type(argname="argument network_configuration", value=network_configuration, expected_type=type_hints["network_configuration"])
            check_type(argname="argument node_fault_tolerance", value=node_fault_tolerance, expected_type=type_hints["node_fault_tolerance"])
            check_type(argname="argument tags", value=tags, expected_type=type_hints["tags"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "appliance_iam_role_arn": appliance_iam_role_arn,
            "appliance_name": appliance_name,
            "environment_type": environment_type,
            "network_configuration": network_configuration,
            "node_fault_tolerance": node_fault_tolerance,
        }
        if tags is not None:
            self._values["tags"] = tags

    @builtins.property
    def appliance_iam_role_arn(self) -> builtins.str:
        '''The ARN of the IAM role the appliance assumes.

        Unlike NetworkConfiguration, a role change is applied synchronously and needs no stabilization.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-backupexternal-appliance.html#cfn-backupexternal-appliance-applianceiamrolearn
        '''
        result = self._values.get("appliance_iam_role_arn")
        assert result is not None, "Required property 'appliance_iam_role_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def appliance_name(self) -> builtins.str:
        '''The name of the appliance.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-backupexternal-appliance.html#cfn-backupexternal-appliance-appliancename
        '''
        result = self._values.get("appliance_name")
        assert result is not None, "Required property 'appliance_name' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def environment_type(self) -> builtins.str:
        '''The environment the appliance runs in.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-backupexternal-appliance.html#cfn-backupexternal-appliance-environmenttype
        '''
        result = self._values.get("environment_type")
        assert result is not None, "Required property 'environment_type' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def network_configuration(
        self,
    ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAppliance.NetworkConfigurationProperty"]:
        '''Network configuration for the appliance.

        Subnet-level settings are fixed at create time; DNS, NTP, and domain settings can be updated.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-backupexternal-appliance.html#cfn-backupexternal-appliance-networkconfiguration
        '''
        result = self._values.get("network_configuration")
        assert result is not None, "Required property 'network_configuration' is missing"
        return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAppliance.NetworkConfigurationProperty"], result)

    @builtins.property
    def node_fault_tolerance(self) -> jsii.Number:
        '''The number of node failures the appliance can tolerate.

        Changing this value requires replacement, because the matching EC2 node instances are provisioned by separate stack resources.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-backupexternal-appliance.html#cfn-backupexternal-appliance-nodefaulttolerance
        '''
        result = self._values.get("node_fault_tolerance")
        assert result is not None, "Required property 'node_fault_tolerance' is missing"
        return typing.cast(jsii.Number, result)

    @builtins.property
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''The tags to associate with the appliance.

        Applied at create time and reconciled on update.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-backupexternal-appliance.html#cfn-backupexternal-appliance-tags
        '''
        result = self._values.get("tags")
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnApplianceProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_backupexternal_efe12b82.IResourceProviderRef, _aws_cdk_0cae9daa.ITaggableV2)
class CfnResourceProvider(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_backupexternal.CfnResourceProvider",
):
    '''Resource Type definition for AWS::BackupExternal::ResourceProvider.

    An AWS Backup external resource provider: a resource (e.g. a VMware vCenter) that an appliance connects to in order to discover and back up resource targets.

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-backupexternal-resourceprovider.html
    :cloudformationResource: AWS::BackupExternal::ResourceProvider
    :exampleMetadata: fixture=_generated

    Example::

        from aws_cdk import CfnTag, CfnTag
        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_backupexternal as backupexternal
        
        cfn_resource_provider = backupexternal.CfnResourceProvider(self, "MyCfnResourceProvider",
            appliance_arn="applianceArn",
            provider_configuration=backupexternal.CfnResourceProvider.ResourceProviderConfigurationProperty(
                mssql_server=backupexternal.CfnResourceProvider.MssqlServerConfigurationProperty(
                    endpoint="endpoint"
                ),
                nas_share=backupexternal.CfnResourceProvider.NasShareConfigurationProperty(
                    protocol="protocol",
                    share_path="sharePath"
                ),
                oracledb_cluster=backupexternal.CfnResourceProvider.OracledbClusterConfigurationProperty(
                    endpoint="endpoint",
        
                    # the properties below are optional
                    alternative_endpoint="alternativeEndpoint"
                ),
                oracledb_server=backupexternal.CfnResourceProvider.OracledbServerConfigurationProperty(
                    endpoint="endpoint"
                ),
                server_host=backupexternal.CfnResourceProvider.ServerHostConfigurationProperty(
                    endpoint="endpoint"
                ),
                vmware_esxi=backupexternal.CfnResourceProvider.VmwareEsxiConfigurationProperty(
                    endpoint="endpoint",
        
                    # the properties below are optional
                    max_concurrent_streams_per_datastore=123,
                    min_free_datastore_space_for_backup_gb=123,
                    min_free_datastore_space_for_backup_percentage=123
                ),
                vmware_vcenter=backupexternal.CfnResourceProvider.VmwareVcenterConfigurationProperty(
                    endpoint="endpoint",
        
                    # the properties below are optional
                    max_concurrent_streams_per_datastore=123,
                    max_concurrent_vm_backups=123,
                    min_free_datastore_space_for_backup_gb=123,
                    min_free_datastore_space_for_backup_percentage=123
                )
            ),
            provider_type="providerType",
            target_configuration=backupexternal.CfnResourceProvider.ResourceTargetConfigurationsProperty(
                mssql_database=backupexternal.CfnResourceProvider.MssqlDatabaseTargetConfigurationProperty(
                    full_backup_after_days=123,
                    is_copy_only_full=False,
        
                    # the properties below are optional
                    backup_stream_count=123,
                    full_backup_after_schedule_expression="fullBackupAfterScheduleExpression",
                    log_backup_frequency_in_minutes=123
                ),
                nas_filesystem=backupexternal.CfnResourceProvider.NasFilesystemTargetConfigurationProperty(
                    allow_unencrypted_data_transfer=False
                ),
                oracledb_database=backupexternal.CfnResourceProvider.OracledbDatabaseTargetConfigurationProperty(
                    full_backup_after_days=123,
        
                    # the properties below are optional
                    backup_channel_count=123,
                    backup_node_host_name="backupNodeHostName",
                    full_backup_after_schedule_expression="fullBackupAfterScheduleExpression",
                    log_backup_frequency_in_minutes=123,
                    log_retention_on_host_in_hours=123
                ),
                server_filesystem=backupexternal.CfnResourceProvider.ServerFilesystemTargetConfigurationProperty(
                    backup_consistency="backupConsistency",
                    post_backup_script=backupexternal.CfnResourceProvider.PostBackupScriptProperty(
                        script_path="scriptPath",
        
                        # the properties below are optional
                        script_params="scriptParams",
                        timeout_in_minutes=123
                    ),
                    pre_backup_script=backupexternal.CfnResourceProvider.PreBackupScriptProperty(
                        continue_backup_on_script_failure=False,
                        script_path="scriptPath",
        
                        # the properties below are optional
                        script_params="scriptParams",
                        timeout_in_minutes=123
                    )
                ),
                vmware_vm=backupexternal.CfnResourceProvider.VmwareVmTargetConfigurationProperty(
                    backup_consistency="backupConsistency"
                )
            ),
        
            # the properties below are optional
            auto_delete_not_found_targets_after_days=123,
            name="name",
            secret_configuration_arn="secretConfigurationArn",
            tags=[CfnTag(
                key="key",
                value="value"
            )],
            target_tag_keys_to_sync=["targetTagKeysToSync"],
            target_tags_on_create=[CfnTag(
                key="key",
                value="value"
            )]
        )
    '''

    def __init__(
        self,
        scope: "_constructs_77d1e7e8.Construct",
        id: builtins.str,
        *,
        appliance_arn: builtins.str,
        provider_configuration: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnResourceProvider.ResourceProviderConfigurationProperty", typing.Dict[builtins.str, typing.Any]]],
        provider_type: builtins.str,
        target_configuration: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnResourceProvider.ResourceTargetConfigurationsProperty", typing.Dict[builtins.str, typing.Any]]],
        auto_delete_not_found_targets_after_days: typing.Optional[jsii.Number] = None,
        name: typing.Optional[builtins.str] = None,
        secret_configuration_arn: typing.Optional[builtins.str] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
        target_tag_keys_to_sync: typing.Optional[typing.Sequence[builtins.str]] = None,
        target_tags_on_create: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]], "_aws_cdk_0cae9daa.IResolvable"]]]] = None,
    ) -> None:
        '''Create a new ``AWS::BackupExternal::ResourceProvider``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param appliance_arn: The ARN of the appliance that connects to this resource provider. Changing this migrates the provider to the new appliance.
        :param provider_configuration: The provider configuration. Exactly one member must be set, matching ProviderType.
        :param provider_type: The type of resource this provider represents. Set at create time and immutable.
        :param target_configuration: Per-target-type configuration applied to targets this provider discovers.
        :param auto_delete_not_found_targets_after_days: Number of days after which a target no longer found at the resource is automatically deleted. -1 disables automatic deletion.
        :param name: A human-readable name for the resource provider.
        :param secret_configuration_arn: The ARN of the secret holding credentials used to connect to the resource.
        :param tags: The tags to associate with the resource provider. Applied at create time and reconciled on update.
        :param target_tag_keys_to_sync: Native resource tag keys to sync onto the discovered resource targets.
        :param target_tags_on_create: Tags applied to each resource target at the time the target is created.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__92e1d7682b7b23076e68a454b5d66f214b6cf2abd038b37ddbc40157b3d681f3)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnResourceProviderProps(
            appliance_arn=appliance_arn,
            provider_configuration=provider_configuration,
            provider_type=provider_type,
            target_configuration=target_configuration,
            auto_delete_not_found_targets_after_days=auto_delete_not_found_targets_after_days,
            name=name,
            secret_configuration_arn=secret_configuration_arn,
            tags=tags,
            target_tag_keys_to_sync=target_tag_keys_to_sync,
            target_tags_on_create=target_tags_on_create,
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="arnForResourceProvider")
    @builtins.classmethod
    def arn_for_resource_provider(
        cls,
        resource: "_aws_backupexternal_efe12b82.IResourceProviderRef",
    ) -> builtins.str:
        '''
        :param resource: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__3eba823ddfcc89ca64198f75a6ff740b7856fae60bfaf5c7097b90087f688c4a)
            check_type(argname="argument resource", value=resource, expected_type=type_hints["resource"])
        return typing.cast(builtins.str, jsii.sinvoke(cls, "arnForResourceProvider", [resource]))

    @jsii.member(jsii_name="isCfnResourceProvider")
    @builtins.classmethod
    def is_cfn_resource_provider(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnResourceProvider.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__e31348ffbd60d590b09ffb6ddd9d65618f46502674b80d1ea604be000c043668)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnResourceProvider", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__5e094a33920919c008f247d89870537b579f281836368740a2b7c8b5db294fd6)
            check_type(argname="argument inspector", value=inspector, expected_type=type_hints["inspector"])
        return typing.cast(None, jsii.invoke(self, "inspect", [inspector]))

    @jsii.member(jsii_name="renderProperties")
    def _render_properties(
        self,
        props: typing.Mapping[builtins.str, typing.Any],
    ) -> typing.Mapping[builtins.str, typing.Any]:
        '''
        :param props: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__588b40433081c967d51e2a00a613cc8e1f6e59b154773b9f4897d572da7a7bee)
            check_type(argname="argument props", value=props, expected_type=type_hints["props"])
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.invoke(self, "renderProperties", [props]))

    @jsii.python.classproperty
    @jsii.member(jsii_name="CFN_RESOURCE_TYPE_NAME")
    @builtins.classmethod
    def CFN_RESOURCE_TYPE_NAME(cls) -> builtins.str:
        '''The CloudFormation resource type name for this resource class.'''
        return typing.cast(builtins.str, jsii.sget(cls, "CFN_RESOURCE_TYPE_NAME"))

    @builtins.property
    @jsii.member(jsii_name="attrAgentComplianceStatus")
    def attr_agent_compliance_status(self) -> builtins.str:
        '''The compliance status of the provider's backup agent.

        :cloudformationAttribute: AgentComplianceStatus
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrAgentComplianceStatus"))

    @builtins.property
    @jsii.member(jsii_name="attrAgentUpgradeStatus")
    def attr_agent_upgrade_status(self) -> builtins.str:
        '''The upgrade status of the provider's backup agent.

        :cloudformationAttribute: AgentUpgradeStatus
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrAgentUpgradeStatus"))

    @builtins.property
    @jsii.member(jsii_name="attrAgentUpgradeStatusMessage")
    def attr_agent_upgrade_status_message(self) -> builtins.str:
        '''A human-readable message describing the agent upgrade status.

        :cloudformationAttribute: AgentUpgradeStatusMessage
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrAgentUpgradeStatusMessage"))

    @builtins.property
    @jsii.member(jsii_name="attrAgentVersionCurrent")
    def attr_agent_version_current(self) -> builtins.str:
        '''The currently installed backup agent version.

        :cloudformationAttribute: AgentVersionCurrent
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrAgentVersionCurrent"))

    @builtins.property
    @jsii.member(jsii_name="attrAgentVersionLatest")
    def attr_agent_version_latest(self) -> builtins.str:
        '''The latest available backup agent version.

        :cloudformationAttribute: AgentVersionLatest
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrAgentVersionLatest"))

    @builtins.property
    @jsii.member(jsii_name="attrArn")
    def attr_arn(self) -> builtins.str:
        '''The Amazon Resource Name (ARN) of the resource provider.

        :cloudformationAttribute: Arn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrArn"))

    @builtins.property
    @jsii.member(jsii_name="attrCreatedAt")
    def attr_created_at(self) -> builtins.str:
        '''The time the resource provider was created.

        :cloudformationAttribute: CreatedAt
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrCreatedAt"))

    @builtins.property
    @jsii.member(jsii_name="attrLastSyncCompletedAt")
    def attr_last_sync_completed_at(self) -> builtins.str:
        '''The time the most recent sync completed.

        :cloudformationAttribute: LastSyncCompletedAt
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrLastSyncCompletedAt"))

    @builtins.property
    @jsii.member(jsii_name="attrLastSyncStartedAt")
    def attr_last_sync_started_at(self) -> builtins.str:
        '''The time the most recent sync started.

        :cloudformationAttribute: LastSyncStartedAt
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrLastSyncStartedAt"))

    @builtins.property
    @jsii.member(jsii_name="attrStatus")
    def attr_status(self) -> builtins.str:
        '''The lifecycle/sync status of the resource provider.

        :cloudformationAttribute: Status
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrStatus"))

    @builtins.property
    @jsii.member(jsii_name="attrStatusMessage")
    def attr_status_message(self) -> builtins.str:
        '''A human-readable message describing the current status.

        :cloudformationAttribute: StatusMessage
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrStatusMessage"))

    @builtins.property
    @jsii.member(jsii_name="attrUpdatedAt")
    def attr_updated_at(self) -> builtins.str:
        '''The time the resource provider was last updated.

        :cloudformationAttribute: UpdatedAt
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrUpdatedAt"))

    @builtins.property
    @jsii.member(jsii_name="cdkTagManager")
    def cdk_tag_manager(self) -> "_aws_cdk_0cae9daa.TagManager":
        '''Tag Manager which manages the tags for this resource.'''
        return typing.cast("_aws_cdk_0cae9daa.TagManager", jsii.get(self, "cdkTagManager"))

    @builtins.property
    @jsii.member(jsii_name="cfnProperties")
    def _cfn_properties(self) -> typing.Mapping[builtins.str, typing.Any]:
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.get(self, "cfnProperties"))

    @builtins.property
    @jsii.member(jsii_name="cfnPropertyNames")
    def _cfn_property_names(self) -> typing.Mapping[builtins.str, builtins.str]:
        return typing.cast(typing.Mapping[builtins.str, builtins.str], jsii.get(self, "cfnPropertyNames"))

    @builtins.property
    @jsii.member(jsii_name="resourceProviderRef")
    def resource_provider_ref(
        self,
    ) -> "_aws_backupexternal_efe12b82.ResourceProviderReference":
        '''A reference to a ResourceProvider resource.'''
        return typing.cast("_aws_backupexternal_efe12b82.ResourceProviderReference", jsii.get(self, "resourceProviderRef"))

    @builtins.property
    @jsii.member(jsii_name="applianceArn")
    def appliance_arn(self) -> builtins.str:
        '''The ARN of the appliance that connects to this resource provider.'''
        return typing.cast(builtins.str, jsii.get(self, "applianceArn"))

    @appliance_arn.setter
    def appliance_arn(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__e54873f30bee35076c714e087bcc04b3e17b74f95ec24cccf9a68a0acc5afd7e)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "applianceArn", value)

    @builtins.property
    @jsii.member(jsii_name="providerConfiguration")
    def provider_configuration(
        self,
    ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceProvider.ResourceProviderConfigurationProperty"]:
        '''The provider configuration.'''
        return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceProvider.ResourceProviderConfigurationProperty"], jsii.get(self, "providerConfiguration"))

    @provider_configuration.setter
    def provider_configuration(
        self,
        value: typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceProvider.ResourceProviderConfigurationProperty"],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__9503c789fb72368b241aff37ae239d2fe6bc002c4473e71c44ad1bef592d2d8e)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "providerConfiguration", value)

    @builtins.property
    @jsii.member(jsii_name="providerType")
    def provider_type(self) -> builtins.str:
        '''The type of resource this provider represents.'''
        return typing.cast(builtins.str, jsii.get(self, "providerType"))

    @provider_type.setter
    def provider_type(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__a766955efb9185ee0119565293f92cd3c4c2f81b4893554b7e29c2487776dfd5)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "providerType", value)

    @builtins.property
    @jsii.member(jsii_name="targetConfiguration")
    def target_configuration(
        self,
    ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceProvider.ResourceTargetConfigurationsProperty"]:
        '''Per-target-type configuration applied to targets this provider discovers.'''
        return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceProvider.ResourceTargetConfigurationsProperty"], jsii.get(self, "targetConfiguration"))

    @target_configuration.setter
    def target_configuration(
        self,
        value: typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceProvider.ResourceTargetConfigurationsProperty"],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__307e9d5c4362e31ffe6b0dc1cab1eeb06eb190d2e9710bb4f7eae7a183a169d9)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "targetConfiguration", value)

    @builtins.property
    @jsii.member(jsii_name="autoDeleteNotFoundTargetsAfterDays")
    def auto_delete_not_found_targets_after_days(self) -> typing.Optional[jsii.Number]:
        '''Number of days after which a target no longer found at the resource is automatically deleted.'''
        return typing.cast(typing.Optional[jsii.Number], jsii.get(self, "autoDeleteNotFoundTargetsAfterDays"))

    @auto_delete_not_found_targets_after_days.setter
    def auto_delete_not_found_targets_after_days(
        self,
        value: typing.Optional[jsii.Number],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__38074335e84235b195ffe6aa69a5270223d43be27415076fa88dd852cdf5d7c0)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "autoDeleteNotFoundTargetsAfterDays", value)

    @builtins.property
    @jsii.member(jsii_name="name")
    def name(self) -> typing.Optional[builtins.str]:
        '''A human-readable name for the resource provider.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "name"))

    @name.setter
    def name(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__91ccdc3b2f5f259b2776762504ad47e3398db9a2524e32ecea8f6b87ed983cf7)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "name", value)

    @builtins.property
    @jsii.member(jsii_name="secretConfigurationArn")
    def secret_configuration_arn(self) -> typing.Optional[builtins.str]:
        '''The ARN of the secret holding credentials used to connect to the resource.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "secretConfigurationArn"))

    @secret_configuration_arn.setter
    def secret_configuration_arn(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__0b8f4a392ab99b2d7a62575a23546e336cf8a880698f0a2d03e601c2a29e76c6)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "secretConfigurationArn", value)

    @builtins.property
    @jsii.member(jsii_name="tags")
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''The tags to associate with the resource provider.'''
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], jsii.get(self, "tags"))

    @tags.setter
    def tags(
        self,
        value: typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__7a2819fa721ba94d8eea1e12c5a22a96cc9335683115480e7a7ff5107d0a3383)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tags", value)

    @builtins.property
    @jsii.member(jsii_name="targetTagKeysToSync")
    def target_tag_keys_to_sync(self) -> typing.Optional[typing.List[builtins.str]]:
        '''Native resource tag keys to sync onto the discovered resource targets.'''
        return typing.cast(typing.Optional[typing.List[builtins.str]], jsii.get(self, "targetTagKeysToSync"))

    @target_tag_keys_to_sync.setter
    def target_tag_keys_to_sync(
        self,
        value: typing.Optional[typing.List[builtins.str]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__17c59150244824b39b30ba24a00ad5ed7ac12977cbd65b72b46f4c0b8033d02b)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "targetTagKeysToSync", value)

    @builtins.property
    @jsii.member(jsii_name="targetTagsOnCreate")
    def target_tags_on_create(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.CfnTag", "_aws_cdk_0cae9daa.IResolvable"]]]]:
        '''Tags applied to each resource target at the time the target is created.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.CfnTag", "_aws_cdk_0cae9daa.IResolvable"]]]], jsii.get(self, "targetTagsOnCreate"))

    @target_tags_on_create.setter
    def target_tags_on_create(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.CfnTag", "_aws_cdk_0cae9daa.IResolvable"]]]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__7d9e824d2f3bcb359610a196f12462dec5bf9bc7314fdfd02858bf3b3d2ad51d)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "targetTagsOnCreate", value)

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_backupexternal.CfnResourceProvider.MssqlDatabaseTargetConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={
            "full_backup_after_days": "fullBackupAfterDays",
            "is_copy_only_full": "isCopyOnlyFull",
            "backup_stream_count": "backupStreamCount",
            "full_backup_after_schedule_expression": "fullBackupAfterScheduleExpression",
            "log_backup_frequency_in_minutes": "logBackupFrequencyInMinutes",
        },
    )
    class MssqlDatabaseTargetConfigurationProperty:
        def __init__(
            self,
            *,
            full_backup_after_days: jsii.Number,
            is_copy_only_full: typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"],
            backup_stream_count: typing.Optional[jsii.Number] = None,
            full_backup_after_schedule_expression: typing.Optional[builtins.str] = None,
            log_backup_frequency_in_minutes: typing.Optional[jsii.Number] = None,
        ) -> None:
            '''Target configuration for Microsoft SQL Server database targets discovered by this provider.

            :param full_backup_after_days: Threshold, in days, that decides whether a backup job takes a full or an incremental backup. A full backup is taken when the target's most recent full backup is older than this many days.
            :param is_copy_only_full: Whether to take a copy-only backup, which does not disturb the normal backup sequence. Used during migration from another backup solution.
            :param backup_stream_count: Number of parallel streams to use for the backup.
            :param full_backup_after_schedule_expression: Optional cron expression that also forces a full backup when no full backup has been taken since it last matched. Evaluated alongside FullBackupAfterDays. Only cron expressions are supported, e.g. cron(0 3 ? * SUN *).
            :param log_backup_frequency_in_minutes: If log backup is enabled, the frequency for log backup in minutes.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-mssqldatabasetargetconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_backupexternal as backupexternal
                
                mssql_database_target_configuration_property = backupexternal.CfnResourceProvider.MssqlDatabaseTargetConfigurationProperty(
                    full_backup_after_days=123,
                    is_copy_only_full=False,
                
                    # the properties below are optional
                    backup_stream_count=123,
                    full_backup_after_schedule_expression="fullBackupAfterScheduleExpression",
                    log_backup_frequency_in_minutes=123
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__540db3b7ee09abff57bd37daa7508bf8c0a262423242693e10db96aa86a7b67a)
                check_type(argname="argument full_backup_after_days", value=full_backup_after_days, expected_type=type_hints["full_backup_after_days"])
                check_type(argname="argument is_copy_only_full", value=is_copy_only_full, expected_type=type_hints["is_copy_only_full"])
                check_type(argname="argument backup_stream_count", value=backup_stream_count, expected_type=type_hints["backup_stream_count"])
                check_type(argname="argument full_backup_after_schedule_expression", value=full_backup_after_schedule_expression, expected_type=type_hints["full_backup_after_schedule_expression"])
                check_type(argname="argument log_backup_frequency_in_minutes", value=log_backup_frequency_in_minutes, expected_type=type_hints["log_backup_frequency_in_minutes"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "full_backup_after_days": full_backup_after_days,
                "is_copy_only_full": is_copy_only_full,
            }
            if backup_stream_count is not None:
                self._values["backup_stream_count"] = backup_stream_count
            if full_backup_after_schedule_expression is not None:
                self._values["full_backup_after_schedule_expression"] = full_backup_after_schedule_expression
            if log_backup_frequency_in_minutes is not None:
                self._values["log_backup_frequency_in_minutes"] = log_backup_frequency_in_minutes

        @builtins.property
        def full_backup_after_days(self) -> jsii.Number:
            '''Threshold, in days, that decides whether a backup job takes a full or an incremental backup.

            A full backup is taken when the target's most recent full backup is older than this many days.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-mssqldatabasetargetconfiguration.html#cfn-backupexternal-resourceprovider-mssqldatabasetargetconfiguration-fullbackupafterdays
            '''
            result = self._values.get("full_backup_after_days")
            assert result is not None, "Required property 'full_backup_after_days' is missing"
            return typing.cast(jsii.Number, result)

        @builtins.property
        def is_copy_only_full(
            self,
        ) -> typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]:
            '''Whether to take a copy-only backup, which does not disturb the normal backup sequence.

            Used during migration from another backup solution.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-mssqldatabasetargetconfiguration.html#cfn-backupexternal-resourceprovider-mssqldatabasetargetconfiguration-iscopyonlyfull
            '''
            result = self._values.get("is_copy_only_full")
            assert result is not None, "Required property 'is_copy_only_full' is missing"
            return typing.cast(typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"], result)

        @builtins.property
        def backup_stream_count(self) -> typing.Optional[jsii.Number]:
            '''Number of parallel streams to use for the backup.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-mssqldatabasetargetconfiguration.html#cfn-backupexternal-resourceprovider-mssqldatabasetargetconfiguration-backupstreamcount
            '''
            result = self._values.get("backup_stream_count")
            return typing.cast(typing.Optional[jsii.Number], result)

        @builtins.property
        def full_backup_after_schedule_expression(
            self,
        ) -> typing.Optional[builtins.str]:
            '''Optional cron expression that also forces a full backup when no full backup has been taken since it last matched.

            Evaluated alongside FullBackupAfterDays. Only cron expressions are supported, e.g. cron(0 3 ? * SUN *).

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-mssqldatabasetargetconfiguration.html#cfn-backupexternal-resourceprovider-mssqldatabasetargetconfiguration-fullbackupafterscheduleexpression
            '''
            result = self._values.get("full_backup_after_schedule_expression")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def log_backup_frequency_in_minutes(self) -> typing.Optional[jsii.Number]:
            '''If log backup is enabled, the frequency for log backup in minutes.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-mssqldatabasetargetconfiguration.html#cfn-backupexternal-resourceprovider-mssqldatabasetargetconfiguration-logbackupfrequencyinminutes
            '''
            result = self._values.get("log_backup_frequency_in_minutes")
            return typing.cast(typing.Optional[jsii.Number], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "MssqlDatabaseTargetConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_backupexternal.CfnResourceProvider.MssqlServerConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={"endpoint": "endpoint"},
    )
    class MssqlServerConfigurationProperty:
        def __init__(self, *, endpoint: builtins.str) -> None:
            '''Provider configuration for a Microsoft SQL Server resource.

            :param endpoint: The network endpoint (IP address, hostname, or FQDN) used to connect to the SQL Server.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-mssqlserverconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_backupexternal as backupexternal
                
                mssql_server_configuration_property = backupexternal.CfnResourceProvider.MssqlServerConfigurationProperty(
                    endpoint="endpoint"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__d6c6a3c7514607d46ae8c0c8fc5215d335a05eee7d95f26862dc1b06d2db6ef9)
                check_type(argname="argument endpoint", value=endpoint, expected_type=type_hints["endpoint"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "endpoint": endpoint,
            }

        @builtins.property
        def endpoint(self) -> builtins.str:
            '''The network endpoint (IP address, hostname, or FQDN) used to connect to the SQL Server.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-mssqlserverconfiguration.html#cfn-backupexternal-resourceprovider-mssqlserverconfiguration-endpoint
            '''
            result = self._values.get("endpoint")
            assert result is not None, "Required property 'endpoint' is missing"
            return typing.cast(builtins.str, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "MssqlServerConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_backupexternal.CfnResourceProvider.NasFilesystemTargetConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={
            "allow_unencrypted_data_transfer": "allowUnencryptedDataTransfer",
        },
    )
    class NasFilesystemTargetConfigurationProperty:
        def __init__(
            self,
            *,
            allow_unencrypted_data_transfer: typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"],
        ) -> None:
            '''Target configuration for NAS filesystem targets discovered by this provider.

            :param allow_unencrypted_data_transfer: Whether to allow unencrypted data transfer when backing up the filesystem.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-nasfilesystemtargetconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_backupexternal as backupexternal
                
                nas_filesystem_target_configuration_property = backupexternal.CfnResourceProvider.NasFilesystemTargetConfigurationProperty(
                    allow_unencrypted_data_transfer=False
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__968289311d0cfb7fd17b657647c728b857c9e74b0858310f3b9e5d0ae87be3d8)
                check_type(argname="argument allow_unencrypted_data_transfer", value=allow_unencrypted_data_transfer, expected_type=type_hints["allow_unencrypted_data_transfer"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "allow_unencrypted_data_transfer": allow_unencrypted_data_transfer,
            }

        @builtins.property
        def allow_unencrypted_data_transfer(
            self,
        ) -> typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]:
            '''Whether to allow unencrypted data transfer when backing up the filesystem.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-nasfilesystemtargetconfiguration.html#cfn-backupexternal-resourceprovider-nasfilesystemtargetconfiguration-allowunencrypteddatatransfer
            '''
            result = self._values.get("allow_unencrypted_data_transfer")
            assert result is not None, "Required property 'allow_unencrypted_data_transfer' is missing"
            return typing.cast(typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "NasFilesystemTargetConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_backupexternal.CfnResourceProvider.NasShareConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={"protocol": "protocol", "share_path": "sharePath"},
    )
    class NasShareConfigurationProperty:
        def __init__(self, *, protocol: builtins.str, share_path: builtins.str) -> None:
            '''Provider configuration for a NAS share resource.

            :param protocol: The protocol used to connect to the NAS share.
            :param share_path: NAS share path (e.g. "10.0.0.1:/nfs_share" or "//10.0.0.1/smb_share").

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-nasshareconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_backupexternal as backupexternal
                
                nas_share_configuration_property = backupexternal.CfnResourceProvider.NasShareConfigurationProperty(
                    protocol="protocol",
                    share_path="sharePath"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__70cb9472e1eb9cd6b327cf93d74b89896dd80a2f35cc2f2585a10c940ebf392d)
                check_type(argname="argument protocol", value=protocol, expected_type=type_hints["protocol"])
                check_type(argname="argument share_path", value=share_path, expected_type=type_hints["share_path"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "protocol": protocol,
                "share_path": share_path,
            }

        @builtins.property
        def protocol(self) -> builtins.str:
            '''The protocol used to connect to the NAS share.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-nasshareconfiguration.html#cfn-backupexternal-resourceprovider-nasshareconfiguration-protocol
            '''
            result = self._values.get("protocol")
            assert result is not None, "Required property 'protocol' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def share_path(self) -> builtins.str:
            '''NAS share path (e.g. "10.0.0.1:/nfs_share" or "//10.0.0.1/smb_share").

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-nasshareconfiguration.html#cfn-backupexternal-resourceprovider-nasshareconfiguration-sharepath
            '''
            result = self._values.get("share_path")
            assert result is not None, "Required property 'share_path' is missing"
            return typing.cast(builtins.str, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "NasShareConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_backupexternal.CfnResourceProvider.OracledbClusterConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={
            "endpoint": "endpoint",
            "alternative_endpoint": "alternativeEndpoint",
        },
    )
    class OracledbClusterConfigurationProperty:
        def __init__(
            self,
            *,
            endpoint: builtins.str,
            alternative_endpoint: typing.Optional[builtins.str] = None,
        ) -> None:
            '''Provider configuration for an Oracle RAC cluster resource.

            :param endpoint: The SCAN endpoint used to connect to the cluster.
            :param alternative_endpoint: Alternative endpoint used if the SCAN endpoint is not directly reachable.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-oracledbclusterconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_backupexternal as backupexternal
                
                oracledb_cluster_configuration_property = backupexternal.CfnResourceProvider.OracledbClusterConfigurationProperty(
                    endpoint="endpoint",
                
                    # the properties below are optional
                    alternative_endpoint="alternativeEndpoint"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__87316146b85eb0fb70206042de24ebea49ddbe0fdd46b6b4a2027e867b1760a4)
                check_type(argname="argument endpoint", value=endpoint, expected_type=type_hints["endpoint"])
                check_type(argname="argument alternative_endpoint", value=alternative_endpoint, expected_type=type_hints["alternative_endpoint"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "endpoint": endpoint,
            }
            if alternative_endpoint is not None:
                self._values["alternative_endpoint"] = alternative_endpoint

        @builtins.property
        def endpoint(self) -> builtins.str:
            '''The SCAN endpoint used to connect to the cluster.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-oracledbclusterconfiguration.html#cfn-backupexternal-resourceprovider-oracledbclusterconfiguration-endpoint
            '''
            result = self._values.get("endpoint")
            assert result is not None, "Required property 'endpoint' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def alternative_endpoint(self) -> typing.Optional[builtins.str]:
            '''Alternative endpoint used if the SCAN endpoint is not directly reachable.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-oracledbclusterconfiguration.html#cfn-backupexternal-resourceprovider-oracledbclusterconfiguration-alternativeendpoint
            '''
            result = self._values.get("alternative_endpoint")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "OracledbClusterConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_backupexternal.CfnResourceProvider.OracledbDatabaseTargetConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={
            "full_backup_after_days": "fullBackupAfterDays",
            "backup_channel_count": "backupChannelCount",
            "backup_node_host_name": "backupNodeHostName",
            "full_backup_after_schedule_expression": "fullBackupAfterScheduleExpression",
            "log_backup_frequency_in_minutes": "logBackupFrequencyInMinutes",
            "log_retention_on_host_in_hours": "logRetentionOnHostInHours",
        },
    )
    class OracledbDatabaseTargetConfigurationProperty:
        def __init__(
            self,
            *,
            full_backup_after_days: jsii.Number,
            backup_channel_count: typing.Optional[jsii.Number] = None,
            backup_node_host_name: typing.Optional[builtins.str] = None,
            full_backup_after_schedule_expression: typing.Optional[builtins.str] = None,
            log_backup_frequency_in_minutes: typing.Optional[jsii.Number] = None,
            log_retention_on_host_in_hours: typing.Optional[jsii.Number] = None,
        ) -> None:
            '''Target configuration for Oracle Database targets discovered by this provider.

            :param full_backup_after_days: Threshold, in days, that decides whether a backup job takes a full or an incremental backup. A full backup is taken when the target's most recent full backup is older than this many days.
            :param backup_channel_count: Number of parallel channels to use for the backup.
            :param backup_node_host_name: Hostname of the node to use as the backup leader.
            :param full_backup_after_schedule_expression: Optional cron expression that also forces a full backup when no full backup has been taken since it last matched. Evaluated alongside FullBackupAfterDays. Only cron expressions are supported, e.g. cron(0 3 ? * SUN *).
            :param log_backup_frequency_in_minutes: If log backup is enabled, the frequency for log backup in minutes.
            :param log_retention_on_host_in_hours: The log retention period for the host in hours.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-oracledbdatabasetargetconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_backupexternal as backupexternal
                
                oracledb_database_target_configuration_property = backupexternal.CfnResourceProvider.OracledbDatabaseTargetConfigurationProperty(
                    full_backup_after_days=123,
                
                    # the properties below are optional
                    backup_channel_count=123,
                    backup_node_host_name="backupNodeHostName",
                    full_backup_after_schedule_expression="fullBackupAfterScheduleExpression",
                    log_backup_frequency_in_minutes=123,
                    log_retention_on_host_in_hours=123
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__cefeec5ae180de7e2f3b75e8fbb2a75e28f9396326d0799b4c82f0b9fd2f4c7a)
                check_type(argname="argument full_backup_after_days", value=full_backup_after_days, expected_type=type_hints["full_backup_after_days"])
                check_type(argname="argument backup_channel_count", value=backup_channel_count, expected_type=type_hints["backup_channel_count"])
                check_type(argname="argument backup_node_host_name", value=backup_node_host_name, expected_type=type_hints["backup_node_host_name"])
                check_type(argname="argument full_backup_after_schedule_expression", value=full_backup_after_schedule_expression, expected_type=type_hints["full_backup_after_schedule_expression"])
                check_type(argname="argument log_backup_frequency_in_minutes", value=log_backup_frequency_in_minutes, expected_type=type_hints["log_backup_frequency_in_minutes"])
                check_type(argname="argument log_retention_on_host_in_hours", value=log_retention_on_host_in_hours, expected_type=type_hints["log_retention_on_host_in_hours"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "full_backup_after_days": full_backup_after_days,
            }
            if backup_channel_count is not None:
                self._values["backup_channel_count"] = backup_channel_count
            if backup_node_host_name is not None:
                self._values["backup_node_host_name"] = backup_node_host_name
            if full_backup_after_schedule_expression is not None:
                self._values["full_backup_after_schedule_expression"] = full_backup_after_schedule_expression
            if log_backup_frequency_in_minutes is not None:
                self._values["log_backup_frequency_in_minutes"] = log_backup_frequency_in_minutes
            if log_retention_on_host_in_hours is not None:
                self._values["log_retention_on_host_in_hours"] = log_retention_on_host_in_hours

        @builtins.property
        def full_backup_after_days(self) -> jsii.Number:
            '''Threshold, in days, that decides whether a backup job takes a full or an incremental backup.

            A full backup is taken when the target's most recent full backup is older than this many days.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-oracledbdatabasetargetconfiguration.html#cfn-backupexternal-resourceprovider-oracledbdatabasetargetconfiguration-fullbackupafterdays
            '''
            result = self._values.get("full_backup_after_days")
            assert result is not None, "Required property 'full_backup_after_days' is missing"
            return typing.cast(jsii.Number, result)

        @builtins.property
        def backup_channel_count(self) -> typing.Optional[jsii.Number]:
            '''Number of parallel channels to use for the backup.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-oracledbdatabasetargetconfiguration.html#cfn-backupexternal-resourceprovider-oracledbdatabasetargetconfiguration-backupchannelcount
            '''
            result = self._values.get("backup_channel_count")
            return typing.cast(typing.Optional[jsii.Number], result)

        @builtins.property
        def backup_node_host_name(self) -> typing.Optional[builtins.str]:
            '''Hostname of the node to use as the backup leader.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-oracledbdatabasetargetconfiguration.html#cfn-backupexternal-resourceprovider-oracledbdatabasetargetconfiguration-backupnodehostname
            '''
            result = self._values.get("backup_node_host_name")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def full_backup_after_schedule_expression(
            self,
        ) -> typing.Optional[builtins.str]:
            '''Optional cron expression that also forces a full backup when no full backup has been taken since it last matched.

            Evaluated alongside FullBackupAfterDays. Only cron expressions are supported, e.g. cron(0 3 ? * SUN *).

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-oracledbdatabasetargetconfiguration.html#cfn-backupexternal-resourceprovider-oracledbdatabasetargetconfiguration-fullbackupafterscheduleexpression
            '''
            result = self._values.get("full_backup_after_schedule_expression")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def log_backup_frequency_in_minutes(self) -> typing.Optional[jsii.Number]:
            '''If log backup is enabled, the frequency for log backup in minutes.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-oracledbdatabasetargetconfiguration.html#cfn-backupexternal-resourceprovider-oracledbdatabasetargetconfiguration-logbackupfrequencyinminutes
            '''
            result = self._values.get("log_backup_frequency_in_minutes")
            return typing.cast(typing.Optional[jsii.Number], result)

        @builtins.property
        def log_retention_on_host_in_hours(self) -> typing.Optional[jsii.Number]:
            '''The log retention period for the host in hours.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-oracledbdatabasetargetconfiguration.html#cfn-backupexternal-resourceprovider-oracledbdatabasetargetconfiguration-logretentiononhostinhours
            '''
            result = self._values.get("log_retention_on_host_in_hours")
            return typing.cast(typing.Optional[jsii.Number], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "OracledbDatabaseTargetConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_backupexternal.CfnResourceProvider.OracledbServerConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={"endpoint": "endpoint"},
    )
    class OracledbServerConfigurationProperty:
        def __init__(self, *, endpoint: builtins.str) -> None:
            '''Provider configuration for a standalone Oracle Database server resource.

            :param endpoint: The network endpoint (IP address, hostname, or FQDN) used to connect to the Oracle Database server.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-oracledbserverconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_backupexternal as backupexternal
                
                oracledb_server_configuration_property = backupexternal.CfnResourceProvider.OracledbServerConfigurationProperty(
                    endpoint="endpoint"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__0f1944389c7bbba3458734752925d6d889299141032af8e80d3eccf90a246b49)
                check_type(argname="argument endpoint", value=endpoint, expected_type=type_hints["endpoint"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "endpoint": endpoint,
            }

        @builtins.property
        def endpoint(self) -> builtins.str:
            '''The network endpoint (IP address, hostname, or FQDN) used to connect to the Oracle Database server.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-oracledbserverconfiguration.html#cfn-backupexternal-resourceprovider-oracledbserverconfiguration-endpoint
            '''
            result = self._values.get("endpoint")
            assert result is not None, "Required property 'endpoint' is missing"
            return typing.cast(builtins.str, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "OracledbServerConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_backupexternal.CfnResourceProvider.PostBackupScriptProperty",
        jsii_struct_bases=[],
        name_mapping={
            "script_path": "scriptPath",
            "script_params": "scriptParams",
            "timeout_in_minutes": "timeoutInMinutes",
        },
    )
    class PostBackupScriptProperty:
        def __init__(
            self,
            *,
            script_path: builtins.str,
            script_params: typing.Optional[builtins.str] = None,
            timeout_in_minutes: typing.Optional[jsii.Number] = None,
        ) -> None:
            '''A script to run after a backup.

            :param script_path: A relative path to a script within the user_scripts folder in the agent installation directory on the server.
            :param script_params: Parameters passed to the script.
            :param timeout_in_minutes: The timeout for the script in minutes.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-postbackupscript.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_backupexternal as backupexternal
                
                post_backup_script_property = backupexternal.CfnResourceProvider.PostBackupScriptProperty(
                    script_path="scriptPath",
                
                    # the properties below are optional
                    script_params="scriptParams",
                    timeout_in_minutes=123
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__8f459372775e38254857823d5e284528154e5fa62cb43be5f2ed4ae19435e806)
                check_type(argname="argument script_path", value=script_path, expected_type=type_hints["script_path"])
                check_type(argname="argument script_params", value=script_params, expected_type=type_hints["script_params"])
                check_type(argname="argument timeout_in_minutes", value=timeout_in_minutes, expected_type=type_hints["timeout_in_minutes"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "script_path": script_path,
            }
            if script_params is not None:
                self._values["script_params"] = script_params
            if timeout_in_minutes is not None:
                self._values["timeout_in_minutes"] = timeout_in_minutes

        @builtins.property
        def script_path(self) -> builtins.str:
            '''A relative path to a script within the user_scripts folder in the agent installation directory on the server.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-postbackupscript.html#cfn-backupexternal-resourceprovider-postbackupscript-scriptpath
            '''
            result = self._values.get("script_path")
            assert result is not None, "Required property 'script_path' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def script_params(self) -> typing.Optional[builtins.str]:
            '''Parameters passed to the script.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-postbackupscript.html#cfn-backupexternal-resourceprovider-postbackupscript-scriptparams
            '''
            result = self._values.get("script_params")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def timeout_in_minutes(self) -> typing.Optional[jsii.Number]:
            '''The timeout for the script in minutes.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-postbackupscript.html#cfn-backupexternal-resourceprovider-postbackupscript-timeoutinminutes
            '''
            result = self._values.get("timeout_in_minutes")
            return typing.cast(typing.Optional[jsii.Number], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "PostBackupScriptProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_backupexternal.CfnResourceProvider.PreBackupScriptProperty",
        jsii_struct_bases=[],
        name_mapping={
            "continue_backup_on_script_failure": "continueBackupOnScriptFailure",
            "script_path": "scriptPath",
            "script_params": "scriptParams",
            "timeout_in_minutes": "timeoutInMinutes",
        },
    )
    class PreBackupScriptProperty:
        def __init__(
            self,
            *,
            continue_backup_on_script_failure: typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"],
            script_path: builtins.str,
            script_params: typing.Optional[builtins.str] = None,
            timeout_in_minutes: typing.Optional[jsii.Number] = None,
        ) -> None:
            '''A script to run before a backup.

            :param continue_backup_on_script_failure: Whether to continue the backup even if the pre-backup script fails.
            :param script_path: A relative path to a script within the user_scripts folder in the agent installation directory on the server.
            :param script_params: Parameters passed to the script.
            :param timeout_in_minutes: The timeout for the script in minutes.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-prebackupscript.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_backupexternal as backupexternal
                
                pre_backup_script_property = backupexternal.CfnResourceProvider.PreBackupScriptProperty(
                    continue_backup_on_script_failure=False,
                    script_path="scriptPath",
                
                    # the properties below are optional
                    script_params="scriptParams",
                    timeout_in_minutes=123
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__e4772b80532a1aa4de35b5f5160ffeaacb328ee2a1b565043815fca780d38ae0)
                check_type(argname="argument continue_backup_on_script_failure", value=continue_backup_on_script_failure, expected_type=type_hints["continue_backup_on_script_failure"])
                check_type(argname="argument script_path", value=script_path, expected_type=type_hints["script_path"])
                check_type(argname="argument script_params", value=script_params, expected_type=type_hints["script_params"])
                check_type(argname="argument timeout_in_minutes", value=timeout_in_minutes, expected_type=type_hints["timeout_in_minutes"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "continue_backup_on_script_failure": continue_backup_on_script_failure,
                "script_path": script_path,
            }
            if script_params is not None:
                self._values["script_params"] = script_params
            if timeout_in_minutes is not None:
                self._values["timeout_in_minutes"] = timeout_in_minutes

        @builtins.property
        def continue_backup_on_script_failure(
            self,
        ) -> typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]:
            '''Whether to continue the backup even if the pre-backup script fails.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-prebackupscript.html#cfn-backupexternal-resourceprovider-prebackupscript-continuebackuponscriptfailure
            '''
            result = self._values.get("continue_backup_on_script_failure")
            assert result is not None, "Required property 'continue_backup_on_script_failure' is missing"
            return typing.cast(typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"], result)

        @builtins.property
        def script_path(self) -> builtins.str:
            '''A relative path to a script within the user_scripts folder in the agent installation directory on the server.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-prebackupscript.html#cfn-backupexternal-resourceprovider-prebackupscript-scriptpath
            '''
            result = self._values.get("script_path")
            assert result is not None, "Required property 'script_path' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def script_params(self) -> typing.Optional[builtins.str]:
            '''Parameters passed to the script.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-prebackupscript.html#cfn-backupexternal-resourceprovider-prebackupscript-scriptparams
            '''
            result = self._values.get("script_params")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def timeout_in_minutes(self) -> typing.Optional[jsii.Number]:
            '''The timeout for the script in minutes.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-prebackupscript.html#cfn-backupexternal-resourceprovider-prebackupscript-timeoutinminutes
            '''
            result = self._values.get("timeout_in_minutes")
            return typing.cast(typing.Optional[jsii.Number], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "PreBackupScriptProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_backupexternal.CfnResourceProvider.ResourceProviderConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={
            "mssql_server": "mssqlServer",
            "nas_share": "nasShare",
            "oracledb_cluster": "oracledbCluster",
            "oracledb_server": "oracledbServer",
            "server_host": "serverHost",
            "vmware_esxi": "vmwareEsxi",
            "vmware_vcenter": "vmwareVcenter",
        },
    )
    class ResourceProviderConfigurationProperty:
        def __init__(
            self,
            *,
            mssql_server: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnResourceProvider.MssqlServerConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            nas_share: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnResourceProvider.NasShareConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            oracledb_cluster: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnResourceProvider.OracledbClusterConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            oracledb_server: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnResourceProvider.OracledbServerConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            server_host: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnResourceProvider.ServerHostConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            vmware_esxi: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnResourceProvider.VmwareEsxiConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            vmware_vcenter: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnResourceProvider.VmwareVcenterConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''The provider configuration.

            Exactly one member must be set, matching ProviderType.

            :param mssql_server: Provider configuration for a Microsoft SQL Server resource.
            :param nas_share: Provider configuration for a NAS share resource.
            :param oracledb_cluster: Provider configuration for an Oracle RAC cluster resource.
            :param oracledb_server: Provider configuration for a standalone Oracle Database server resource.
            :param server_host: Provider configuration for a server host resource (Windows or Linux).
            :param vmware_esxi: Provider configuration for a VMware ESXi resource.
            :param vmware_vcenter: Provider configuration for a VMware vCenter resource.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-resourceproviderconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_backupexternal as backupexternal
                
                resource_provider_configuration_property = backupexternal.CfnResourceProvider.ResourceProviderConfigurationProperty(
                    mssql_server=backupexternal.CfnResourceProvider.MssqlServerConfigurationProperty(
                        endpoint="endpoint"
                    ),
                    nas_share=backupexternal.CfnResourceProvider.NasShareConfigurationProperty(
                        protocol="protocol",
                        share_path="sharePath"
                    ),
                    oracledb_cluster=backupexternal.CfnResourceProvider.OracledbClusterConfigurationProperty(
                        endpoint="endpoint",
                
                        # the properties below are optional
                        alternative_endpoint="alternativeEndpoint"
                    ),
                    oracledb_server=backupexternal.CfnResourceProvider.OracledbServerConfigurationProperty(
                        endpoint="endpoint"
                    ),
                    server_host=backupexternal.CfnResourceProvider.ServerHostConfigurationProperty(
                        endpoint="endpoint"
                    ),
                    vmware_esxi=backupexternal.CfnResourceProvider.VmwareEsxiConfigurationProperty(
                        endpoint="endpoint",
                
                        # the properties below are optional
                        max_concurrent_streams_per_datastore=123,
                        min_free_datastore_space_for_backup_gb=123,
                        min_free_datastore_space_for_backup_percentage=123
                    ),
                    vmware_vcenter=backupexternal.CfnResourceProvider.VmwareVcenterConfigurationProperty(
                        endpoint="endpoint",
                
                        # the properties below are optional
                        max_concurrent_streams_per_datastore=123,
                        max_concurrent_vm_backups=123,
                        min_free_datastore_space_for_backup_gb=123,
                        min_free_datastore_space_for_backup_percentage=123
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__2d5f242378aac9a45ab80261ad46baef4dbd9ce289e2b7dfc567391b171b1891)
                check_type(argname="argument mssql_server", value=mssql_server, expected_type=type_hints["mssql_server"])
                check_type(argname="argument nas_share", value=nas_share, expected_type=type_hints["nas_share"])
                check_type(argname="argument oracledb_cluster", value=oracledb_cluster, expected_type=type_hints["oracledb_cluster"])
                check_type(argname="argument oracledb_server", value=oracledb_server, expected_type=type_hints["oracledb_server"])
                check_type(argname="argument server_host", value=server_host, expected_type=type_hints["server_host"])
                check_type(argname="argument vmware_esxi", value=vmware_esxi, expected_type=type_hints["vmware_esxi"])
                check_type(argname="argument vmware_vcenter", value=vmware_vcenter, expected_type=type_hints["vmware_vcenter"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if mssql_server is not None:
                self._values["mssql_server"] = mssql_server
            if nas_share is not None:
                self._values["nas_share"] = nas_share
            if oracledb_cluster is not None:
                self._values["oracledb_cluster"] = oracledb_cluster
            if oracledb_server is not None:
                self._values["oracledb_server"] = oracledb_server
            if server_host is not None:
                self._values["server_host"] = server_host
            if vmware_esxi is not None:
                self._values["vmware_esxi"] = vmware_esxi
            if vmware_vcenter is not None:
                self._values["vmware_vcenter"] = vmware_vcenter

        @builtins.property
        def mssql_server(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceProvider.MssqlServerConfigurationProperty"]]:
            '''Provider configuration for a Microsoft SQL Server resource.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-resourceproviderconfiguration.html#cfn-backupexternal-resourceprovider-resourceproviderconfiguration-mssqlserver
            '''
            result = self._values.get("mssql_server")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceProvider.MssqlServerConfigurationProperty"]], result)

        @builtins.property
        def nas_share(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceProvider.NasShareConfigurationProperty"]]:
            '''Provider configuration for a NAS share resource.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-resourceproviderconfiguration.html#cfn-backupexternal-resourceprovider-resourceproviderconfiguration-nasshare
            '''
            result = self._values.get("nas_share")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceProvider.NasShareConfigurationProperty"]], result)

        @builtins.property
        def oracledb_cluster(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceProvider.OracledbClusterConfigurationProperty"]]:
            '''Provider configuration for an Oracle RAC cluster resource.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-resourceproviderconfiguration.html#cfn-backupexternal-resourceprovider-resourceproviderconfiguration-oracledbcluster
            '''
            result = self._values.get("oracledb_cluster")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceProvider.OracledbClusterConfigurationProperty"]], result)

        @builtins.property
        def oracledb_server(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceProvider.OracledbServerConfigurationProperty"]]:
            '''Provider configuration for a standalone Oracle Database server resource.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-resourceproviderconfiguration.html#cfn-backupexternal-resourceprovider-resourceproviderconfiguration-oracledbserver
            '''
            result = self._values.get("oracledb_server")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceProvider.OracledbServerConfigurationProperty"]], result)

        @builtins.property
        def server_host(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceProvider.ServerHostConfigurationProperty"]]:
            '''Provider configuration for a server host resource (Windows or Linux).

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-resourceproviderconfiguration.html#cfn-backupexternal-resourceprovider-resourceproviderconfiguration-serverhost
            '''
            result = self._values.get("server_host")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceProvider.ServerHostConfigurationProperty"]], result)

        @builtins.property
        def vmware_esxi(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceProvider.VmwareEsxiConfigurationProperty"]]:
            '''Provider configuration for a VMware ESXi resource.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-resourceproviderconfiguration.html#cfn-backupexternal-resourceprovider-resourceproviderconfiguration-vmwareesxi
            '''
            result = self._values.get("vmware_esxi")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceProvider.VmwareEsxiConfigurationProperty"]], result)

        @builtins.property
        def vmware_vcenter(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceProvider.VmwareVcenterConfigurationProperty"]]:
            '''Provider configuration for a VMware vCenter resource.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-resourceproviderconfiguration.html#cfn-backupexternal-resourceprovider-resourceproviderconfiguration-vmwarevcenter
            '''
            result = self._values.get("vmware_vcenter")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceProvider.VmwareVcenterConfigurationProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "ResourceProviderConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_backupexternal.CfnResourceProvider.ResourceTargetConfigurationsProperty",
        jsii_struct_bases=[],
        name_mapping={
            "mssql_database": "mssqlDatabase",
            "nas_filesystem": "nasFilesystem",
            "oracledb_database": "oracledbDatabase",
            "server_filesystem": "serverFilesystem",
            "vmware_vm": "vmwareVm",
        },
    )
    class ResourceTargetConfigurationsProperty:
        def __init__(
            self,
            *,
            mssql_database: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnResourceProvider.MssqlDatabaseTargetConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            nas_filesystem: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnResourceProvider.NasFilesystemTargetConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            oracledb_database: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnResourceProvider.OracledbDatabaseTargetConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            server_filesystem: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnResourceProvider.ServerFilesystemTargetConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            vmware_vm: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnResourceProvider.VmwareVmTargetConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''Per-target-type configuration applied to targets this provider discovers.

            :param mssql_database: Target configuration for Microsoft SQL Server database targets discovered by this provider.
            :param nas_filesystem: Target configuration for NAS filesystem targets discovered by this provider.
            :param oracledb_database: Target configuration for Oracle Database targets discovered by this provider.
            :param server_filesystem: Target configuration for server filesystem targets discovered by this provider.
            :param vmware_vm: Target configuration for VMware VM targets discovered by this provider.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-resourcetargetconfigurations.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_backupexternal as backupexternal
                
                resource_target_configurations_property = backupexternal.CfnResourceProvider.ResourceTargetConfigurationsProperty(
                    mssql_database=backupexternal.CfnResourceProvider.MssqlDatabaseTargetConfigurationProperty(
                        full_backup_after_days=123,
                        is_copy_only_full=False,
                
                        # the properties below are optional
                        backup_stream_count=123,
                        full_backup_after_schedule_expression="fullBackupAfterScheduleExpression",
                        log_backup_frequency_in_minutes=123
                    ),
                    nas_filesystem=backupexternal.CfnResourceProvider.NasFilesystemTargetConfigurationProperty(
                        allow_unencrypted_data_transfer=False
                    ),
                    oracledb_database=backupexternal.CfnResourceProvider.OracledbDatabaseTargetConfigurationProperty(
                        full_backup_after_days=123,
                
                        # the properties below are optional
                        backup_channel_count=123,
                        backup_node_host_name="backupNodeHostName",
                        full_backup_after_schedule_expression="fullBackupAfterScheduleExpression",
                        log_backup_frequency_in_minutes=123,
                        log_retention_on_host_in_hours=123
                    ),
                    server_filesystem=backupexternal.CfnResourceProvider.ServerFilesystemTargetConfigurationProperty(
                        backup_consistency="backupConsistency",
                        post_backup_script=backupexternal.CfnResourceProvider.PostBackupScriptProperty(
                            script_path="scriptPath",
                
                            # the properties below are optional
                            script_params="scriptParams",
                            timeout_in_minutes=123
                        ),
                        pre_backup_script=backupexternal.CfnResourceProvider.PreBackupScriptProperty(
                            continue_backup_on_script_failure=False,
                            script_path="scriptPath",
                
                            # the properties below are optional
                            script_params="scriptParams",
                            timeout_in_minutes=123
                        )
                    ),
                    vmware_vm=backupexternal.CfnResourceProvider.VmwareVmTargetConfigurationProperty(
                        backup_consistency="backupConsistency"
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__00b6a6bf40fc95b9c95370b99cd9b2fa104da31b3d7555950d9b040b575de5d3)
                check_type(argname="argument mssql_database", value=mssql_database, expected_type=type_hints["mssql_database"])
                check_type(argname="argument nas_filesystem", value=nas_filesystem, expected_type=type_hints["nas_filesystem"])
                check_type(argname="argument oracledb_database", value=oracledb_database, expected_type=type_hints["oracledb_database"])
                check_type(argname="argument server_filesystem", value=server_filesystem, expected_type=type_hints["server_filesystem"])
                check_type(argname="argument vmware_vm", value=vmware_vm, expected_type=type_hints["vmware_vm"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if mssql_database is not None:
                self._values["mssql_database"] = mssql_database
            if nas_filesystem is not None:
                self._values["nas_filesystem"] = nas_filesystem
            if oracledb_database is not None:
                self._values["oracledb_database"] = oracledb_database
            if server_filesystem is not None:
                self._values["server_filesystem"] = server_filesystem
            if vmware_vm is not None:
                self._values["vmware_vm"] = vmware_vm

        @builtins.property
        def mssql_database(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceProvider.MssqlDatabaseTargetConfigurationProperty"]]:
            '''Target configuration for Microsoft SQL Server database targets discovered by this provider.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-resourcetargetconfigurations.html#cfn-backupexternal-resourceprovider-resourcetargetconfigurations-mssqldatabase
            '''
            result = self._values.get("mssql_database")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceProvider.MssqlDatabaseTargetConfigurationProperty"]], result)

        @builtins.property
        def nas_filesystem(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceProvider.NasFilesystemTargetConfigurationProperty"]]:
            '''Target configuration for NAS filesystem targets discovered by this provider.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-resourcetargetconfigurations.html#cfn-backupexternal-resourceprovider-resourcetargetconfigurations-nasfilesystem
            '''
            result = self._values.get("nas_filesystem")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceProvider.NasFilesystemTargetConfigurationProperty"]], result)

        @builtins.property
        def oracledb_database(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceProvider.OracledbDatabaseTargetConfigurationProperty"]]:
            '''Target configuration for Oracle Database targets discovered by this provider.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-resourcetargetconfigurations.html#cfn-backupexternal-resourceprovider-resourcetargetconfigurations-oracledbdatabase
            '''
            result = self._values.get("oracledb_database")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceProvider.OracledbDatabaseTargetConfigurationProperty"]], result)

        @builtins.property
        def server_filesystem(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceProvider.ServerFilesystemTargetConfigurationProperty"]]:
            '''Target configuration for server filesystem targets discovered by this provider.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-resourcetargetconfigurations.html#cfn-backupexternal-resourceprovider-resourcetargetconfigurations-serverfilesystem
            '''
            result = self._values.get("server_filesystem")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceProvider.ServerFilesystemTargetConfigurationProperty"]], result)

        @builtins.property
        def vmware_vm(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceProvider.VmwareVmTargetConfigurationProperty"]]:
            '''Target configuration for VMware VM targets discovered by this provider.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-resourcetargetconfigurations.html#cfn-backupexternal-resourceprovider-resourcetargetconfigurations-vmwarevm
            '''
            result = self._values.get("vmware_vm")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceProvider.VmwareVmTargetConfigurationProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "ResourceTargetConfigurationsProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_backupexternal.CfnResourceProvider.ServerFilesystemTargetConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={
            "backup_consistency": "backupConsistency",
            "post_backup_script": "postBackupScript",
            "pre_backup_script": "preBackupScript",
        },
    )
    class ServerFilesystemTargetConfigurationProperty:
        def __init__(
            self,
            *,
            backup_consistency: typing.Optional[builtins.str] = None,
            post_backup_script: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnResourceProvider.PostBackupScriptProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            pre_backup_script: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnResourceProvider.PreBackupScriptProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''Target configuration for server filesystem targets discovered by this provider.

            :param backup_consistency: The backup consistency level to use for server filesystem targets.
            :param post_backup_script: A script to run after a backup.
            :param pre_backup_script: A script to run before a backup.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-serverfilesystemtargetconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_backupexternal as backupexternal
                
                server_filesystem_target_configuration_property = backupexternal.CfnResourceProvider.ServerFilesystemTargetConfigurationProperty(
                    backup_consistency="backupConsistency",
                    post_backup_script=backupexternal.CfnResourceProvider.PostBackupScriptProperty(
                        script_path="scriptPath",
                
                        # the properties below are optional
                        script_params="scriptParams",
                        timeout_in_minutes=123
                    ),
                    pre_backup_script=backupexternal.CfnResourceProvider.PreBackupScriptProperty(
                        continue_backup_on_script_failure=False,
                        script_path="scriptPath",
                
                        # the properties below are optional
                        script_params="scriptParams",
                        timeout_in_minutes=123
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__548299e70122bd2162cf1f5954456b8e9b3fe244c2e6f7431411d1f676374534)
                check_type(argname="argument backup_consistency", value=backup_consistency, expected_type=type_hints["backup_consistency"])
                check_type(argname="argument post_backup_script", value=post_backup_script, expected_type=type_hints["post_backup_script"])
                check_type(argname="argument pre_backup_script", value=pre_backup_script, expected_type=type_hints["pre_backup_script"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if backup_consistency is not None:
                self._values["backup_consistency"] = backup_consistency
            if post_backup_script is not None:
                self._values["post_backup_script"] = post_backup_script
            if pre_backup_script is not None:
                self._values["pre_backup_script"] = pre_backup_script

        @builtins.property
        def backup_consistency(self) -> typing.Optional[builtins.str]:
            '''The backup consistency level to use for server filesystem targets.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-serverfilesystemtargetconfiguration.html#cfn-backupexternal-resourceprovider-serverfilesystemtargetconfiguration-backupconsistency
            '''
            result = self._values.get("backup_consistency")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def post_backup_script(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceProvider.PostBackupScriptProperty"]]:
            '''A script to run after a backup.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-serverfilesystemtargetconfiguration.html#cfn-backupexternal-resourceprovider-serverfilesystemtargetconfiguration-postbackupscript
            '''
            result = self._values.get("post_backup_script")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceProvider.PostBackupScriptProperty"]], result)

        @builtins.property
        def pre_backup_script(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceProvider.PreBackupScriptProperty"]]:
            '''A script to run before a backup.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-serverfilesystemtargetconfiguration.html#cfn-backupexternal-resourceprovider-serverfilesystemtargetconfiguration-prebackupscript
            '''
            result = self._values.get("pre_backup_script")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceProvider.PreBackupScriptProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "ServerFilesystemTargetConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_backupexternal.CfnResourceProvider.ServerHostConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={"endpoint": "endpoint"},
    )
    class ServerHostConfigurationProperty:
        def __init__(self, *, endpoint: builtins.str) -> None:
            '''Provider configuration for a server host resource (Windows or Linux).

            :param endpoint: The network endpoint (IP address, hostname, or FQDN) used to connect to the server host.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-serverhostconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_backupexternal as backupexternal
                
                server_host_configuration_property = backupexternal.CfnResourceProvider.ServerHostConfigurationProperty(
                    endpoint="endpoint"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__1c5be95c7e0de9f7540c324ac1fc894f8b9989211915e493badd7fd9970e45a4)
                check_type(argname="argument endpoint", value=endpoint, expected_type=type_hints["endpoint"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "endpoint": endpoint,
            }

        @builtins.property
        def endpoint(self) -> builtins.str:
            '''The network endpoint (IP address, hostname, or FQDN) used to connect to the server host.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-serverhostconfiguration.html#cfn-backupexternal-resourceprovider-serverhostconfiguration-endpoint
            '''
            result = self._values.get("endpoint")
            assert result is not None, "Required property 'endpoint' is missing"
            return typing.cast(builtins.str, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "ServerHostConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_backupexternal.CfnResourceProvider.VmwareEsxiConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={
            "endpoint": "endpoint",
            "max_concurrent_streams_per_datastore": "maxConcurrentStreamsPerDatastore",
            "min_free_datastore_space_for_backup_gb": "minFreeDatastoreSpaceForBackupGb",
            "min_free_datastore_space_for_backup_percentage": "minFreeDatastoreSpaceForBackupPercentage",
        },
    )
    class VmwareEsxiConfigurationProperty:
        def __init__(
            self,
            *,
            endpoint: builtins.str,
            max_concurrent_streams_per_datastore: typing.Optional[jsii.Number] = None,
            min_free_datastore_space_for_backup_gb: typing.Optional[jsii.Number] = None,
            min_free_datastore_space_for_backup_percentage: typing.Optional[jsii.Number] = None,
        ) -> None:
            '''Provider configuration for a VMware ESXi resource.

            :param endpoint: The network endpoint (IP address, hostname, or FQDN) used to connect to the ESXi host.
            :param max_concurrent_streams_per_datastore: Maximum number of concurrent backup streams per datastore.
            :param min_free_datastore_space_for_backup_gb: Minimum GB of free datastore space required for a backup to proceed. Only one of MinFreeDatastoreSpaceForBackupPercentage or MinFreeDatastoreSpaceForBackupGB may be set.
            :param min_free_datastore_space_for_backup_percentage: Minimum percentage of free datastore space required for a backup to proceed. Only one of MinFreeDatastoreSpaceForBackupPercentage or MinFreeDatastoreSpaceForBackupGB may be set.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-vmwareesxiconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_backupexternal as backupexternal
                
                vmware_esxi_configuration_property = backupexternal.CfnResourceProvider.VmwareEsxiConfigurationProperty(
                    endpoint="endpoint",
                
                    # the properties below are optional
                    max_concurrent_streams_per_datastore=123,
                    min_free_datastore_space_for_backup_gb=123,
                    min_free_datastore_space_for_backup_percentage=123
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__f45bedce3f6117296968c66fe6a507d5da7b6824bb70ec3cdef45fbef59f3252)
                check_type(argname="argument endpoint", value=endpoint, expected_type=type_hints["endpoint"])
                check_type(argname="argument max_concurrent_streams_per_datastore", value=max_concurrent_streams_per_datastore, expected_type=type_hints["max_concurrent_streams_per_datastore"])
                check_type(argname="argument min_free_datastore_space_for_backup_gb", value=min_free_datastore_space_for_backup_gb, expected_type=type_hints["min_free_datastore_space_for_backup_gb"])
                check_type(argname="argument min_free_datastore_space_for_backup_percentage", value=min_free_datastore_space_for_backup_percentage, expected_type=type_hints["min_free_datastore_space_for_backup_percentage"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "endpoint": endpoint,
            }
            if max_concurrent_streams_per_datastore is not None:
                self._values["max_concurrent_streams_per_datastore"] = max_concurrent_streams_per_datastore
            if min_free_datastore_space_for_backup_gb is not None:
                self._values["min_free_datastore_space_for_backup_gb"] = min_free_datastore_space_for_backup_gb
            if min_free_datastore_space_for_backup_percentage is not None:
                self._values["min_free_datastore_space_for_backup_percentage"] = min_free_datastore_space_for_backup_percentage

        @builtins.property
        def endpoint(self) -> builtins.str:
            '''The network endpoint (IP address, hostname, or FQDN) used to connect to the ESXi host.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-vmwareesxiconfiguration.html#cfn-backupexternal-resourceprovider-vmwareesxiconfiguration-endpoint
            '''
            result = self._values.get("endpoint")
            assert result is not None, "Required property 'endpoint' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def max_concurrent_streams_per_datastore(self) -> typing.Optional[jsii.Number]:
            '''Maximum number of concurrent backup streams per datastore.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-vmwareesxiconfiguration.html#cfn-backupexternal-resourceprovider-vmwareesxiconfiguration-maxconcurrentstreamsperdatastore
            '''
            result = self._values.get("max_concurrent_streams_per_datastore")
            return typing.cast(typing.Optional[jsii.Number], result)

        @builtins.property
        def min_free_datastore_space_for_backup_gb(
            self,
        ) -> typing.Optional[jsii.Number]:
            '''Minimum GB of free datastore space required for a backup to proceed.

            Only one of MinFreeDatastoreSpaceForBackupPercentage or MinFreeDatastoreSpaceForBackupGB may be set.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-vmwareesxiconfiguration.html#cfn-backupexternal-resourceprovider-vmwareesxiconfiguration-minfreedatastorespaceforbackupgb
            '''
            result = self._values.get("min_free_datastore_space_for_backup_gb")
            return typing.cast(typing.Optional[jsii.Number], result)

        @builtins.property
        def min_free_datastore_space_for_backup_percentage(
            self,
        ) -> typing.Optional[jsii.Number]:
            '''Minimum percentage of free datastore space required for a backup to proceed.

            Only one of MinFreeDatastoreSpaceForBackupPercentage or MinFreeDatastoreSpaceForBackupGB may be set.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-vmwareesxiconfiguration.html#cfn-backupexternal-resourceprovider-vmwareesxiconfiguration-minfreedatastorespaceforbackuppercentage
            '''
            result = self._values.get("min_free_datastore_space_for_backup_percentage")
            return typing.cast(typing.Optional[jsii.Number], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "VmwareEsxiConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_backupexternal.CfnResourceProvider.VmwareVcenterConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={
            "endpoint": "endpoint",
            "max_concurrent_streams_per_datastore": "maxConcurrentStreamsPerDatastore",
            "max_concurrent_vm_backups": "maxConcurrentVmBackups",
            "min_free_datastore_space_for_backup_gb": "minFreeDatastoreSpaceForBackupGb",
            "min_free_datastore_space_for_backup_percentage": "minFreeDatastoreSpaceForBackupPercentage",
        },
    )
    class VmwareVcenterConfigurationProperty:
        def __init__(
            self,
            *,
            endpoint: builtins.str,
            max_concurrent_streams_per_datastore: typing.Optional[jsii.Number] = None,
            max_concurrent_vm_backups: typing.Optional[jsii.Number] = None,
            min_free_datastore_space_for_backup_gb: typing.Optional[jsii.Number] = None,
            min_free_datastore_space_for_backup_percentage: typing.Optional[jsii.Number] = None,
        ) -> None:
            '''Provider configuration for a VMware vCenter resource.

            :param endpoint: The network endpoint (IP address, hostname, or FQDN) used to connect to the vCenter.
            :param max_concurrent_streams_per_datastore: Maximum number of concurrent backup streams per datastore.
            :param max_concurrent_vm_backups: Maximum number of VMs that can be backed up concurrently from a vCenter.
            :param min_free_datastore_space_for_backup_gb: Minimum GB of free datastore space required for a backup to proceed. Only one of MinFreeDatastoreSpaceForBackupPercentage or MinFreeDatastoreSpaceForBackupGB may be set.
            :param min_free_datastore_space_for_backup_percentage: Minimum percentage of free datastore space required for a backup to proceed. Only one of MinFreeDatastoreSpaceForBackupPercentage or MinFreeDatastoreSpaceForBackupGB may be set.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-vmwarevcenterconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_backupexternal as backupexternal
                
                vmware_vcenter_configuration_property = backupexternal.CfnResourceProvider.VmwareVcenterConfigurationProperty(
                    endpoint="endpoint",
                
                    # the properties below are optional
                    max_concurrent_streams_per_datastore=123,
                    max_concurrent_vm_backups=123,
                    min_free_datastore_space_for_backup_gb=123,
                    min_free_datastore_space_for_backup_percentage=123
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__f00223e1e9d28b73eda5a17d973993c5e56e0ba06815850f28680be5ee24087b)
                check_type(argname="argument endpoint", value=endpoint, expected_type=type_hints["endpoint"])
                check_type(argname="argument max_concurrent_streams_per_datastore", value=max_concurrent_streams_per_datastore, expected_type=type_hints["max_concurrent_streams_per_datastore"])
                check_type(argname="argument max_concurrent_vm_backups", value=max_concurrent_vm_backups, expected_type=type_hints["max_concurrent_vm_backups"])
                check_type(argname="argument min_free_datastore_space_for_backup_gb", value=min_free_datastore_space_for_backup_gb, expected_type=type_hints["min_free_datastore_space_for_backup_gb"])
                check_type(argname="argument min_free_datastore_space_for_backup_percentage", value=min_free_datastore_space_for_backup_percentage, expected_type=type_hints["min_free_datastore_space_for_backup_percentage"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "endpoint": endpoint,
            }
            if max_concurrent_streams_per_datastore is not None:
                self._values["max_concurrent_streams_per_datastore"] = max_concurrent_streams_per_datastore
            if max_concurrent_vm_backups is not None:
                self._values["max_concurrent_vm_backups"] = max_concurrent_vm_backups
            if min_free_datastore_space_for_backup_gb is not None:
                self._values["min_free_datastore_space_for_backup_gb"] = min_free_datastore_space_for_backup_gb
            if min_free_datastore_space_for_backup_percentage is not None:
                self._values["min_free_datastore_space_for_backup_percentage"] = min_free_datastore_space_for_backup_percentage

        @builtins.property
        def endpoint(self) -> builtins.str:
            '''The network endpoint (IP address, hostname, or FQDN) used to connect to the vCenter.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-vmwarevcenterconfiguration.html#cfn-backupexternal-resourceprovider-vmwarevcenterconfiguration-endpoint
            '''
            result = self._values.get("endpoint")
            assert result is not None, "Required property 'endpoint' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def max_concurrent_streams_per_datastore(self) -> typing.Optional[jsii.Number]:
            '''Maximum number of concurrent backup streams per datastore.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-vmwarevcenterconfiguration.html#cfn-backupexternal-resourceprovider-vmwarevcenterconfiguration-maxconcurrentstreamsperdatastore
            '''
            result = self._values.get("max_concurrent_streams_per_datastore")
            return typing.cast(typing.Optional[jsii.Number], result)

        @builtins.property
        def max_concurrent_vm_backups(self) -> typing.Optional[jsii.Number]:
            '''Maximum number of VMs that can be backed up concurrently from a vCenter.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-vmwarevcenterconfiguration.html#cfn-backupexternal-resourceprovider-vmwarevcenterconfiguration-maxconcurrentvmbackups
            '''
            result = self._values.get("max_concurrent_vm_backups")
            return typing.cast(typing.Optional[jsii.Number], result)

        @builtins.property
        def min_free_datastore_space_for_backup_gb(
            self,
        ) -> typing.Optional[jsii.Number]:
            '''Minimum GB of free datastore space required for a backup to proceed.

            Only one of MinFreeDatastoreSpaceForBackupPercentage or MinFreeDatastoreSpaceForBackupGB may be set.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-vmwarevcenterconfiguration.html#cfn-backupexternal-resourceprovider-vmwarevcenterconfiguration-minfreedatastorespaceforbackupgb
            '''
            result = self._values.get("min_free_datastore_space_for_backup_gb")
            return typing.cast(typing.Optional[jsii.Number], result)

        @builtins.property
        def min_free_datastore_space_for_backup_percentage(
            self,
        ) -> typing.Optional[jsii.Number]:
            '''Minimum percentage of free datastore space required for a backup to proceed.

            Only one of MinFreeDatastoreSpaceForBackupPercentage or MinFreeDatastoreSpaceForBackupGB may be set.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-vmwarevcenterconfiguration.html#cfn-backupexternal-resourceprovider-vmwarevcenterconfiguration-minfreedatastorespaceforbackuppercentage
            '''
            result = self._values.get("min_free_datastore_space_for_backup_percentage")
            return typing.cast(typing.Optional[jsii.Number], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "VmwareVcenterConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_backupexternal.CfnResourceProvider.VmwareVmTargetConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={"backup_consistency": "backupConsistency"},
    )
    class VmwareVmTargetConfigurationProperty:
        def __init__(
            self,
            *,
            backup_consistency: typing.Optional[builtins.str] = None,
        ) -> None:
            '''Target configuration for VMware VM targets discovered by this provider.

            :param backup_consistency: The backup consistency level to use for VMware VM targets.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-vmwarevmtargetconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_backupexternal as backupexternal
                
                vmware_vm_target_configuration_property = backupexternal.CfnResourceProvider.VmwareVmTargetConfigurationProperty(
                    backup_consistency="backupConsistency"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__71d4c09c825061e61990221f68599bbfc3ed6eda1a90b48fadb5d5e4a28725c0)
                check_type(argname="argument backup_consistency", value=backup_consistency, expected_type=type_hints["backup_consistency"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if backup_consistency is not None:
                self._values["backup_consistency"] = backup_consistency

        @builtins.property
        def backup_consistency(self) -> typing.Optional[builtins.str]:
            '''The backup consistency level to use for VMware VM targets.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourceprovider-vmwarevmtargetconfiguration.html#cfn-backupexternal-resourceprovider-vmwarevmtargetconfiguration-backupconsistency
            '''
            result = self._values.get("backup_consistency")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "VmwareVmTargetConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_backupexternal.CfnResourceProviderProps",
    jsii_struct_bases=[],
    name_mapping={
        "appliance_arn": "applianceArn",
        "provider_configuration": "providerConfiguration",
        "provider_type": "providerType",
        "target_configuration": "targetConfiguration",
        "auto_delete_not_found_targets_after_days": "autoDeleteNotFoundTargetsAfterDays",
        "name": "name",
        "secret_configuration_arn": "secretConfigurationArn",
        "tags": "tags",
        "target_tag_keys_to_sync": "targetTagKeysToSync",
        "target_tags_on_create": "targetTagsOnCreate",
    },
)
class CfnResourceProviderProps:
    def __init__(
        self,
        *,
        appliance_arn: builtins.str,
        provider_configuration: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnResourceProvider.ResourceProviderConfigurationProperty", typing.Dict[builtins.str, typing.Any]]],
        provider_type: builtins.str,
        target_configuration: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnResourceProvider.ResourceTargetConfigurationsProperty", typing.Dict[builtins.str, typing.Any]]],
        auto_delete_not_found_targets_after_days: typing.Optional[jsii.Number] = None,
        name: typing.Optional[builtins.str] = None,
        secret_configuration_arn: typing.Optional[builtins.str] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
        target_tag_keys_to_sync: typing.Optional[typing.Sequence[builtins.str]] = None,
        target_tags_on_create: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]], "_aws_cdk_0cae9daa.IResolvable"]]]] = None,
    ) -> None:
        '''Properties for defining a ``CfnResourceProvider``.

        :param appliance_arn: The ARN of the appliance that connects to this resource provider. Changing this migrates the provider to the new appliance.
        :param provider_configuration: The provider configuration. Exactly one member must be set, matching ProviderType.
        :param provider_type: The type of resource this provider represents. Set at create time and immutable.
        :param target_configuration: Per-target-type configuration applied to targets this provider discovers.
        :param auto_delete_not_found_targets_after_days: Number of days after which a target no longer found at the resource is automatically deleted. -1 disables automatic deletion.
        :param name: A human-readable name for the resource provider.
        :param secret_configuration_arn: The ARN of the secret holding credentials used to connect to the resource.
        :param tags: The tags to associate with the resource provider. Applied at create time and reconciled on update.
        :param target_tag_keys_to_sync: Native resource tag keys to sync onto the discovered resource targets.
        :param target_tags_on_create: Tags applied to each resource target at the time the target is created.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-backupexternal-resourceprovider.html
        :exampleMetadata: fixture=_generated

        Example::

            from aws_cdk import CfnTag, CfnTag
            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_backupexternal as backupexternal
            
            cfn_resource_provider_props = backupexternal.CfnResourceProviderProps(
                appliance_arn="applianceArn",
                provider_configuration=backupexternal.CfnResourceProvider.ResourceProviderConfigurationProperty(
                    mssql_server=backupexternal.CfnResourceProvider.MssqlServerConfigurationProperty(
                        endpoint="endpoint"
                    ),
                    nas_share=backupexternal.CfnResourceProvider.NasShareConfigurationProperty(
                        protocol="protocol",
                        share_path="sharePath"
                    ),
                    oracledb_cluster=backupexternal.CfnResourceProvider.OracledbClusterConfigurationProperty(
                        endpoint="endpoint",
            
                        # the properties below are optional
                        alternative_endpoint="alternativeEndpoint"
                    ),
                    oracledb_server=backupexternal.CfnResourceProvider.OracledbServerConfigurationProperty(
                        endpoint="endpoint"
                    ),
                    server_host=backupexternal.CfnResourceProvider.ServerHostConfigurationProperty(
                        endpoint="endpoint"
                    ),
                    vmware_esxi=backupexternal.CfnResourceProvider.VmwareEsxiConfigurationProperty(
                        endpoint="endpoint",
            
                        # the properties below are optional
                        max_concurrent_streams_per_datastore=123,
                        min_free_datastore_space_for_backup_gb=123,
                        min_free_datastore_space_for_backup_percentage=123
                    ),
                    vmware_vcenter=backupexternal.CfnResourceProvider.VmwareVcenterConfigurationProperty(
                        endpoint="endpoint",
            
                        # the properties below are optional
                        max_concurrent_streams_per_datastore=123,
                        max_concurrent_vm_backups=123,
                        min_free_datastore_space_for_backup_gb=123,
                        min_free_datastore_space_for_backup_percentage=123
                    )
                ),
                provider_type="providerType",
                target_configuration=backupexternal.CfnResourceProvider.ResourceTargetConfigurationsProperty(
                    mssql_database=backupexternal.CfnResourceProvider.MssqlDatabaseTargetConfigurationProperty(
                        full_backup_after_days=123,
                        is_copy_only_full=False,
            
                        # the properties below are optional
                        backup_stream_count=123,
                        full_backup_after_schedule_expression="fullBackupAfterScheduleExpression",
                        log_backup_frequency_in_minutes=123
                    ),
                    nas_filesystem=backupexternal.CfnResourceProvider.NasFilesystemTargetConfigurationProperty(
                        allow_unencrypted_data_transfer=False
                    ),
                    oracledb_database=backupexternal.CfnResourceProvider.OracledbDatabaseTargetConfigurationProperty(
                        full_backup_after_days=123,
            
                        # the properties below are optional
                        backup_channel_count=123,
                        backup_node_host_name="backupNodeHostName",
                        full_backup_after_schedule_expression="fullBackupAfterScheduleExpression",
                        log_backup_frequency_in_minutes=123,
                        log_retention_on_host_in_hours=123
                    ),
                    server_filesystem=backupexternal.CfnResourceProvider.ServerFilesystemTargetConfigurationProperty(
                        backup_consistency="backupConsistency",
                        post_backup_script=backupexternal.CfnResourceProvider.PostBackupScriptProperty(
                            script_path="scriptPath",
            
                            # the properties below are optional
                            script_params="scriptParams",
                            timeout_in_minutes=123
                        ),
                        pre_backup_script=backupexternal.CfnResourceProvider.PreBackupScriptProperty(
                            continue_backup_on_script_failure=False,
                            script_path="scriptPath",
            
                            # the properties below are optional
                            script_params="scriptParams",
                            timeout_in_minutes=123
                        )
                    ),
                    vmware_vm=backupexternal.CfnResourceProvider.VmwareVmTargetConfigurationProperty(
                        backup_consistency="backupConsistency"
                    )
                ),
            
                # the properties below are optional
                auto_delete_not_found_targets_after_days=123,
                name="name",
                secret_configuration_arn="secretConfigurationArn",
                tags=[CfnTag(
                    key="key",
                    value="value"
                )],
                target_tag_keys_to_sync=["targetTagKeysToSync"],
                target_tags_on_create=[CfnTag(
                    key="key",
                    value="value"
                )]
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__fe4604423fe65375deb03b9f6dacba340f319acb751d55ec587d84f5dd409f0e)
            check_type(argname="argument appliance_arn", value=appliance_arn, expected_type=type_hints["appliance_arn"])
            check_type(argname="argument provider_configuration", value=provider_configuration, expected_type=type_hints["provider_configuration"])
            check_type(argname="argument provider_type", value=provider_type, expected_type=type_hints["provider_type"])
            check_type(argname="argument target_configuration", value=target_configuration, expected_type=type_hints["target_configuration"])
            check_type(argname="argument auto_delete_not_found_targets_after_days", value=auto_delete_not_found_targets_after_days, expected_type=type_hints["auto_delete_not_found_targets_after_days"])
            check_type(argname="argument name", value=name, expected_type=type_hints["name"])
            check_type(argname="argument secret_configuration_arn", value=secret_configuration_arn, expected_type=type_hints["secret_configuration_arn"])
            check_type(argname="argument tags", value=tags, expected_type=type_hints["tags"])
            check_type(argname="argument target_tag_keys_to_sync", value=target_tag_keys_to_sync, expected_type=type_hints["target_tag_keys_to_sync"])
            check_type(argname="argument target_tags_on_create", value=target_tags_on_create, expected_type=type_hints["target_tags_on_create"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "appliance_arn": appliance_arn,
            "provider_configuration": provider_configuration,
            "provider_type": provider_type,
            "target_configuration": target_configuration,
        }
        if auto_delete_not_found_targets_after_days is not None:
            self._values["auto_delete_not_found_targets_after_days"] = auto_delete_not_found_targets_after_days
        if name is not None:
            self._values["name"] = name
        if secret_configuration_arn is not None:
            self._values["secret_configuration_arn"] = secret_configuration_arn
        if tags is not None:
            self._values["tags"] = tags
        if target_tag_keys_to_sync is not None:
            self._values["target_tag_keys_to_sync"] = target_tag_keys_to_sync
        if target_tags_on_create is not None:
            self._values["target_tags_on_create"] = target_tags_on_create

    @builtins.property
    def appliance_arn(self) -> builtins.str:
        '''The ARN of the appliance that connects to this resource provider.

        Changing this migrates the provider to the new appliance.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-backupexternal-resourceprovider.html#cfn-backupexternal-resourceprovider-appliancearn
        '''
        result = self._values.get("appliance_arn")
        assert result is not None, "Required property 'appliance_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def provider_configuration(
        self,
    ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceProvider.ResourceProviderConfigurationProperty"]:
        '''The provider configuration.

        Exactly one member must be set, matching ProviderType.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-backupexternal-resourceprovider.html#cfn-backupexternal-resourceprovider-providerconfiguration
        '''
        result = self._values.get("provider_configuration")
        assert result is not None, "Required property 'provider_configuration' is missing"
        return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceProvider.ResourceProviderConfigurationProperty"], result)

    @builtins.property
    def provider_type(self) -> builtins.str:
        '''The type of resource this provider represents.

        Set at create time and immutable.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-backupexternal-resourceprovider.html#cfn-backupexternal-resourceprovider-providertype
        '''
        result = self._values.get("provider_type")
        assert result is not None, "Required property 'provider_type' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def target_configuration(
        self,
    ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceProvider.ResourceTargetConfigurationsProperty"]:
        '''Per-target-type configuration applied to targets this provider discovers.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-backupexternal-resourceprovider.html#cfn-backupexternal-resourceprovider-targetconfiguration
        '''
        result = self._values.get("target_configuration")
        assert result is not None, "Required property 'target_configuration' is missing"
        return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceProvider.ResourceTargetConfigurationsProperty"], result)

    @builtins.property
    def auto_delete_not_found_targets_after_days(self) -> typing.Optional[jsii.Number]:
        '''Number of days after which a target no longer found at the resource is automatically deleted.

        -1 disables automatic deletion.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-backupexternal-resourceprovider.html#cfn-backupexternal-resourceprovider-autodeletenotfoundtargetsafterdays
        '''
        result = self._values.get("auto_delete_not_found_targets_after_days")
        return typing.cast(typing.Optional[jsii.Number], result)

    @builtins.property
    def name(self) -> typing.Optional[builtins.str]:
        '''A human-readable name for the resource provider.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-backupexternal-resourceprovider.html#cfn-backupexternal-resourceprovider-name
        '''
        result = self._values.get("name")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def secret_configuration_arn(self) -> typing.Optional[builtins.str]:
        '''The ARN of the secret holding credentials used to connect to the resource.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-backupexternal-resourceprovider.html#cfn-backupexternal-resourceprovider-secretconfigurationarn
        '''
        result = self._values.get("secret_configuration_arn")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''The tags to associate with the resource provider.

        Applied at create time and reconciled on update.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-backupexternal-resourceprovider.html#cfn-backupexternal-resourceprovider-tags
        '''
        result = self._values.get("tags")
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], result)

    @builtins.property
    def target_tag_keys_to_sync(self) -> typing.Optional[typing.List[builtins.str]]:
        '''Native resource tag keys to sync onto the discovered resource targets.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-backupexternal-resourceprovider.html#cfn-backupexternal-resourceprovider-targettagkeystosync
        '''
        result = self._values.get("target_tag_keys_to_sync")
        return typing.cast(typing.Optional[typing.List[builtins.str]], result)

    @builtins.property
    def target_tags_on_create(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.CfnTag", "_aws_cdk_0cae9daa.IResolvable"]]]]:
        '''Tags applied to each resource target at the time the target is created.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-backupexternal-resourceprovider.html#cfn-backupexternal-resourceprovider-targettagsoncreate
        '''
        result = self._values.get("target_tags_on_create")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.CfnTag", "_aws_cdk_0cae9daa.IResolvable"]]]], result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnResourceProviderProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_backupexternal_efe12b82.IResourceTargetRef, _aws_cdk_0cae9daa.ITaggableV2)
class CfnResourceTarget(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_backupexternal.CfnResourceTarget",
):
    '''Resource Type definition for AWS::BackupExternal::ResourceTarget.

    An individual backup target (e.g. a VMware VM, database, or filesystem) discovered under a resource provider. Targets are discovered by a provider, not created directly; this type adopts an existing target by its Arn to manage its configuration and tags through CloudFormation.

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-backupexternal-resourcetarget.html
    :cloudformationResource: AWS::BackupExternal::ResourceTarget
    :exampleMetadata: fixture=_generated

    Example::

        from aws_cdk import CfnTag
        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_backupexternal as backupexternal
        
        cfn_resource_target = backupexternal.CfnResourceTarget(self, "MyCfnResourceTarget",
            arn="arn",
        
            # the properties below are optional
            name="name",
            tags=[CfnTag(
                key="key",
                value="value"
            )],
            target_configuration=backupexternal.CfnResourceTarget.ResourceTargetConfigurationProperty(
                mssql_database=backupexternal.CfnResourceTarget.MssqlDatabaseTargetConfigurationProperty(
                    full_backup_after_days=123,
                    is_copy_only_full=False,
        
                    # the properties below are optional
                    backup_stream_count=123,
                    full_backup_after_schedule_expression="fullBackupAfterScheduleExpression",
                    log_backup_frequency_in_minutes=123
                ),
                nas_filesystem=backupexternal.CfnResourceTarget.NasFilesystemTargetConfigurationProperty(
                    allow_unencrypted_data_transfer=False
                ),
                oracledb_database=backupexternal.CfnResourceTarget.OracledbDatabaseTargetConfigurationProperty(
                    full_backup_after_days=123,
        
                    # the properties below are optional
                    backup_channel_count=123,
                    backup_node_host_name="backupNodeHostName",
                    full_backup_after_schedule_expression="fullBackupAfterScheduleExpression",
                    log_backup_frequency_in_minutes=123,
                    log_retention_on_host_in_hours=123
                ),
                server_filesystem=backupexternal.CfnResourceTarget.ServerFilesystemTargetConfigurationProperty(
                    backup_consistency="backupConsistency",
                    post_backup_script=backupexternal.CfnResourceTarget.PostBackupScriptProperty(
                        script_path="scriptPath",
        
                        # the properties below are optional
                        script_params="scriptParams",
                        timeout_in_minutes=123
                    ),
                    pre_backup_script=backupexternal.CfnResourceTarget.PreBackupScriptProperty(
                        continue_backup_on_script_failure=False,
                        script_path="scriptPath",
        
                        # the properties below are optional
                        script_params="scriptParams",
                        timeout_in_minutes=123
                    )
                ),
                vmware_vm=backupexternal.CfnResourceTarget.VmwareVmTargetConfigurationProperty(
                    backup_consistency="backupConsistency"
                )
            ),
            target_configuration_source="targetConfigurationSource"
        )
    '''

    def __init__(
        self,
        scope: "_constructs_77d1e7e8.Construct",
        id: builtins.str,
        *,
        arn: builtins.str,
        name: typing.Optional[builtins.str] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
        target_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnResourceTarget.ResourceTargetConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        target_configuration_source: typing.Optional[builtins.str] = None,
    ) -> None:
        '''Create a new ``AWS::BackupExternal::ResourceTarget``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param arn: The ARN of the resource target. Supplied to adopt an existing discovered target.
        :param name: A customer-assigned name for the resource target.
        :param tags: The tags associated with the resource target.
        :param target_configuration: Per-target-type backup configuration. Exactly one member is set, matching TargetType.
        :param target_configuration_source: Whether the target's backup configuration is inherited from its provider or set on the target itself.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__ecd97d7947938a045406d9f3e50e16533c5e68062b66c3d262536b06dfac72fb)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnResourceTargetProps(
            arn=arn,
            name=name,
            tags=tags,
            target_configuration=target_configuration,
            target_configuration_source=target_configuration_source,
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="isCfnResourceTarget")
    @builtins.classmethod
    def is_cfn_resource_target(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnResourceTarget.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__78a4878cd66ac3d5f4e4a179cc4df37a29a21ae0ed8cc4d9f8d2c98822d6c248)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnResourceTarget", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__4c3b4d29566d5612d296ff81ac5c07e2614e3a96f5fd1aba80244703dc1788af)
            check_type(argname="argument inspector", value=inspector, expected_type=type_hints["inspector"])
        return typing.cast(None, jsii.invoke(self, "inspect", [inspector]))

    @jsii.member(jsii_name="renderProperties")
    def _render_properties(
        self,
        props: typing.Mapping[builtins.str, typing.Any],
    ) -> typing.Mapping[builtins.str, typing.Any]:
        '''
        :param props: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__a658a36d18e1e71138c89fc9f25cdd52965d402070243083e5428e4e9003a1d8)
            check_type(argname="argument props", value=props, expected_type=type_hints["props"])
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.invoke(self, "renderProperties", [props]))

    @jsii.python.classproperty
    @jsii.member(jsii_name="CFN_RESOURCE_TYPE_NAME")
    @builtins.classmethod
    def CFN_RESOURCE_TYPE_NAME(cls) -> builtins.str:
        '''The CloudFormation resource type name for this resource class.'''
        return typing.cast(builtins.str, jsii.sget(cls, "CFN_RESOURCE_TYPE_NAME"))

    @builtins.property
    @jsii.member(jsii_name="attrCreatedAt")
    def attr_created_at(self) -> builtins.str:
        '''The time the target was discovered.

        :cloudformationAttribute: CreatedAt
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrCreatedAt"))

    @builtins.property
    @jsii.member(jsii_name="attrExternalIdentifier")
    def attr_external_identifier(self) -> builtins.str:
        '''The identifier of the target in the external system that the provider discovered it from.

        :cloudformationAttribute: ExternalIdentifier
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrExternalIdentifier"))

    @builtins.property
    @jsii.member(jsii_name="attrExternalName")
    def attr_external_name(self) -> builtins.str:
        '''The name of the target in the external system that the provider discovered it from.

        :cloudformationAttribute: ExternalName
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrExternalName"))

    @builtins.property
    @jsii.member(jsii_name="attrLastSyncedAt")
    def attr_last_synced_at(self) -> builtins.str:
        '''The time the target was last synced by its provider.

        :cloudformationAttribute: LastSyncedAt
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrLastSyncedAt"))

    @builtins.property
    @jsii.member(jsii_name="attrProviderArn")
    def attr_provider_arn(self) -> builtins.str:
        '''The ARN of the resource provider that discovered this target.

        :cloudformationAttribute: ProviderArn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrProviderArn"))

    @builtins.property
    @jsii.member(jsii_name="attrProviderType")
    def attr_provider_type(self) -> builtins.str:
        '''The type of the resource provider that discovered this target.

        :cloudformationAttribute: ProviderType
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrProviderType"))

    @builtins.property
    @jsii.member(jsii_name="attrStatus")
    def attr_status(self) -> builtins.str:
        '''The lifecycle status of the resource target.

        :cloudformationAttribute: Status
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrStatus"))

    @builtins.property
    @jsii.member(jsii_name="attrStatusMessage")
    def attr_status_message(self) -> builtins.str:
        '''A human-readable message describing the current status.

        :cloudformationAttribute: StatusMessage
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrStatusMessage"))

    @builtins.property
    @jsii.member(jsii_name="attrTargetType")
    def attr_target_type(self) -> builtins.str:
        '''The type of the resource target.

        :cloudformationAttribute: TargetType
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrTargetType"))

    @builtins.property
    @jsii.member(jsii_name="attrUpdatedAt")
    def attr_updated_at(self) -> builtins.str:
        '''The time the target was last updated.

        :cloudformationAttribute: UpdatedAt
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrUpdatedAt"))

    @builtins.property
    @jsii.member(jsii_name="cdkTagManager")
    def cdk_tag_manager(self) -> "_aws_cdk_0cae9daa.TagManager":
        '''Tag Manager which manages the tags for this resource.'''
        return typing.cast("_aws_cdk_0cae9daa.TagManager", jsii.get(self, "cdkTagManager"))

    @builtins.property
    @jsii.member(jsii_name="cfnProperties")
    def _cfn_properties(self) -> typing.Mapping[builtins.str, typing.Any]:
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.get(self, "cfnProperties"))

    @builtins.property
    @jsii.member(jsii_name="cfnPropertyNames")
    def _cfn_property_names(self) -> typing.Mapping[builtins.str, builtins.str]:
        return typing.cast(typing.Mapping[builtins.str, builtins.str], jsii.get(self, "cfnPropertyNames"))

    @builtins.property
    @jsii.member(jsii_name="resourceTargetRef")
    def resource_target_ref(
        self,
    ) -> "_aws_backupexternal_efe12b82.ResourceTargetReference":
        '''A reference to a ResourceTarget resource.'''
        return typing.cast("_aws_backupexternal_efe12b82.ResourceTargetReference", jsii.get(self, "resourceTargetRef"))

    @builtins.property
    @jsii.member(jsii_name="arn")
    def arn(self) -> builtins.str:
        '''The ARN of the resource target.'''
        return typing.cast(builtins.str, jsii.get(self, "arn"))

    @arn.setter
    def arn(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__2d07c7e9e4399ada78ef92a718064e9fb0e5f01e97c035264d58ba8125f56139)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "arn", value)

    @builtins.property
    @jsii.member(jsii_name="name")
    def name(self) -> typing.Optional[builtins.str]:
        '''A customer-assigned name for the resource target.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "name"))

    @name.setter
    def name(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__8f96901e090adf7e5793edc083dee117e16bef451abd31be633b1f7e7f77f193)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "name", value)

    @builtins.property
    @jsii.member(jsii_name="tags")
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''The tags associated with the resource target.'''
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], jsii.get(self, "tags"))

    @tags.setter
    def tags(
        self,
        value: typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__4f1ae97e0af45cd1fa79ba24bc30e9d2e47e5c0318b7231b85b3690ebc5911bc)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tags", value)

    @builtins.property
    @jsii.member(jsii_name="targetConfiguration")
    def target_configuration(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceTarget.ResourceTargetConfigurationProperty"]]:
        '''Per-target-type backup configuration.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceTarget.ResourceTargetConfigurationProperty"]], jsii.get(self, "targetConfiguration"))

    @target_configuration.setter
    def target_configuration(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceTarget.ResourceTargetConfigurationProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__8eb856f050467fd3c6a284b4de3dc51e6b17a7f2465162289a2fa1ceadccf6cc)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "targetConfiguration", value)

    @builtins.property
    @jsii.member(jsii_name="targetConfigurationSource")
    def target_configuration_source(self) -> typing.Optional[builtins.str]:
        '''Whether the target's backup configuration is inherited from its provider or set on the target itself.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "targetConfigurationSource"))

    @target_configuration_source.setter
    def target_configuration_source(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__61d9f6a284f3a51891064a9762b9362987bfc8df27f03206ad7f1c0f5b1cd9bb)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "targetConfigurationSource", value)

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_backupexternal.CfnResourceTarget.MssqlDatabaseTargetConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={
            "full_backup_after_days": "fullBackupAfterDays",
            "is_copy_only_full": "isCopyOnlyFull",
            "backup_stream_count": "backupStreamCount",
            "full_backup_after_schedule_expression": "fullBackupAfterScheduleExpression",
            "log_backup_frequency_in_minutes": "logBackupFrequencyInMinutes",
        },
    )
    class MssqlDatabaseTargetConfigurationProperty:
        def __init__(
            self,
            *,
            full_backup_after_days: jsii.Number,
            is_copy_only_full: typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"],
            backup_stream_count: typing.Optional[jsii.Number] = None,
            full_backup_after_schedule_expression: typing.Optional[builtins.str] = None,
            log_backup_frequency_in_minutes: typing.Optional[jsii.Number] = None,
        ) -> None:
            '''Target configuration for Microsoft SQL Server database targets.

            :param full_backup_after_days: Threshold, in days, that decides whether a backup job takes a full or an incremental backup. A full backup is taken when the target's most recent full backup is older than this many days.
            :param is_copy_only_full: Whether to take a copy-only backup, which does not disturb the normal backup sequence. Used during migration from another backup solution.
            :param backup_stream_count: Number of parallel streams to use for the backup.
            :param full_backup_after_schedule_expression: Optional cron expression that also forces a full backup when no full backup has been taken since it last matched. Evaluated alongside FullBackupAfterDays. Only cron expressions are supported, e.g. cron(0 3 ? * SUN *).
            :param log_backup_frequency_in_minutes: If log backup is enabled, the frequency for log backup in minutes.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourcetarget-mssqldatabasetargetconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_backupexternal as backupexternal
                
                mssql_database_target_configuration_property = backupexternal.CfnResourceTarget.MssqlDatabaseTargetConfigurationProperty(
                    full_backup_after_days=123,
                    is_copy_only_full=False,
                
                    # the properties below are optional
                    backup_stream_count=123,
                    full_backup_after_schedule_expression="fullBackupAfterScheduleExpression",
                    log_backup_frequency_in_minutes=123
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__6eb8ce9226a07ec7179f5c3ffa57b73ae94f089ad0b41db388c2260bcf638076)
                check_type(argname="argument full_backup_after_days", value=full_backup_after_days, expected_type=type_hints["full_backup_after_days"])
                check_type(argname="argument is_copy_only_full", value=is_copy_only_full, expected_type=type_hints["is_copy_only_full"])
                check_type(argname="argument backup_stream_count", value=backup_stream_count, expected_type=type_hints["backup_stream_count"])
                check_type(argname="argument full_backup_after_schedule_expression", value=full_backup_after_schedule_expression, expected_type=type_hints["full_backup_after_schedule_expression"])
                check_type(argname="argument log_backup_frequency_in_minutes", value=log_backup_frequency_in_minutes, expected_type=type_hints["log_backup_frequency_in_minutes"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "full_backup_after_days": full_backup_after_days,
                "is_copy_only_full": is_copy_only_full,
            }
            if backup_stream_count is not None:
                self._values["backup_stream_count"] = backup_stream_count
            if full_backup_after_schedule_expression is not None:
                self._values["full_backup_after_schedule_expression"] = full_backup_after_schedule_expression
            if log_backup_frequency_in_minutes is not None:
                self._values["log_backup_frequency_in_minutes"] = log_backup_frequency_in_minutes

        @builtins.property
        def full_backup_after_days(self) -> jsii.Number:
            '''Threshold, in days, that decides whether a backup job takes a full or an incremental backup.

            A full backup is taken when the target's most recent full backup is older than this many days.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourcetarget-mssqldatabasetargetconfiguration.html#cfn-backupexternal-resourcetarget-mssqldatabasetargetconfiguration-fullbackupafterdays
            '''
            result = self._values.get("full_backup_after_days")
            assert result is not None, "Required property 'full_backup_after_days' is missing"
            return typing.cast(jsii.Number, result)

        @builtins.property
        def is_copy_only_full(
            self,
        ) -> typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]:
            '''Whether to take a copy-only backup, which does not disturb the normal backup sequence.

            Used during migration from another backup solution.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourcetarget-mssqldatabasetargetconfiguration.html#cfn-backupexternal-resourcetarget-mssqldatabasetargetconfiguration-iscopyonlyfull
            '''
            result = self._values.get("is_copy_only_full")
            assert result is not None, "Required property 'is_copy_only_full' is missing"
            return typing.cast(typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"], result)

        @builtins.property
        def backup_stream_count(self) -> typing.Optional[jsii.Number]:
            '''Number of parallel streams to use for the backup.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourcetarget-mssqldatabasetargetconfiguration.html#cfn-backupexternal-resourcetarget-mssqldatabasetargetconfiguration-backupstreamcount
            '''
            result = self._values.get("backup_stream_count")
            return typing.cast(typing.Optional[jsii.Number], result)

        @builtins.property
        def full_backup_after_schedule_expression(
            self,
        ) -> typing.Optional[builtins.str]:
            '''Optional cron expression that also forces a full backup when no full backup has been taken since it last matched.

            Evaluated alongside FullBackupAfterDays. Only cron expressions are supported, e.g. cron(0 3 ? * SUN *).

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourcetarget-mssqldatabasetargetconfiguration.html#cfn-backupexternal-resourcetarget-mssqldatabasetargetconfiguration-fullbackupafterscheduleexpression
            '''
            result = self._values.get("full_backup_after_schedule_expression")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def log_backup_frequency_in_minutes(self) -> typing.Optional[jsii.Number]:
            '''If log backup is enabled, the frequency for log backup in minutes.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourcetarget-mssqldatabasetargetconfiguration.html#cfn-backupexternal-resourcetarget-mssqldatabasetargetconfiguration-logbackupfrequencyinminutes
            '''
            result = self._values.get("log_backup_frequency_in_minutes")
            return typing.cast(typing.Optional[jsii.Number], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "MssqlDatabaseTargetConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_backupexternal.CfnResourceTarget.NasFilesystemTargetConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={
            "allow_unencrypted_data_transfer": "allowUnencryptedDataTransfer",
        },
    )
    class NasFilesystemTargetConfigurationProperty:
        def __init__(
            self,
            *,
            allow_unencrypted_data_transfer: typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"],
        ) -> None:
            '''Target configuration for NAS filesystem targets.

            :param allow_unencrypted_data_transfer: Whether to allow unencrypted data transfer when backing up the filesystem.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourcetarget-nasfilesystemtargetconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_backupexternal as backupexternal
                
                nas_filesystem_target_configuration_property = backupexternal.CfnResourceTarget.NasFilesystemTargetConfigurationProperty(
                    allow_unencrypted_data_transfer=False
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__7abb1c71fa40179f33ff65fc599a30026999ca15618f41edc10c1846d4b4ec37)
                check_type(argname="argument allow_unencrypted_data_transfer", value=allow_unencrypted_data_transfer, expected_type=type_hints["allow_unencrypted_data_transfer"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "allow_unencrypted_data_transfer": allow_unencrypted_data_transfer,
            }

        @builtins.property
        def allow_unencrypted_data_transfer(
            self,
        ) -> typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]:
            '''Whether to allow unencrypted data transfer when backing up the filesystem.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourcetarget-nasfilesystemtargetconfiguration.html#cfn-backupexternal-resourcetarget-nasfilesystemtargetconfiguration-allowunencrypteddatatransfer
            '''
            result = self._values.get("allow_unencrypted_data_transfer")
            assert result is not None, "Required property 'allow_unencrypted_data_transfer' is missing"
            return typing.cast(typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "NasFilesystemTargetConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_backupexternal.CfnResourceTarget.OracledbDatabaseTargetConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={
            "full_backup_after_days": "fullBackupAfterDays",
            "backup_channel_count": "backupChannelCount",
            "backup_node_host_name": "backupNodeHostName",
            "full_backup_after_schedule_expression": "fullBackupAfterScheduleExpression",
            "log_backup_frequency_in_minutes": "logBackupFrequencyInMinutes",
            "log_retention_on_host_in_hours": "logRetentionOnHostInHours",
        },
    )
    class OracledbDatabaseTargetConfigurationProperty:
        def __init__(
            self,
            *,
            full_backup_after_days: jsii.Number,
            backup_channel_count: typing.Optional[jsii.Number] = None,
            backup_node_host_name: typing.Optional[builtins.str] = None,
            full_backup_after_schedule_expression: typing.Optional[builtins.str] = None,
            log_backup_frequency_in_minutes: typing.Optional[jsii.Number] = None,
            log_retention_on_host_in_hours: typing.Optional[jsii.Number] = None,
        ) -> None:
            '''Target configuration for Oracle Database targets.

            :param full_backup_after_days: Threshold, in days, that decides whether a backup job takes a full or an incremental backup. A full backup is taken when the target's most recent full backup is older than this many days.
            :param backup_channel_count: Number of parallel channels to use for the backup.
            :param backup_node_host_name: Hostname of the node to use as the backup leader.
            :param full_backup_after_schedule_expression: Optional cron expression that also forces a full backup when no full backup has been taken since it last matched. Evaluated alongside FullBackupAfterDays. Only cron expressions are supported, e.g. cron(0 3 ? * SUN *).
            :param log_backup_frequency_in_minutes: If log backup is enabled, the frequency for log backup in minutes.
            :param log_retention_on_host_in_hours: The log retention period for the host in hours.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourcetarget-oracledbdatabasetargetconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_backupexternal as backupexternal
                
                oracledb_database_target_configuration_property = backupexternal.CfnResourceTarget.OracledbDatabaseTargetConfigurationProperty(
                    full_backup_after_days=123,
                
                    # the properties below are optional
                    backup_channel_count=123,
                    backup_node_host_name="backupNodeHostName",
                    full_backup_after_schedule_expression="fullBackupAfterScheduleExpression",
                    log_backup_frequency_in_minutes=123,
                    log_retention_on_host_in_hours=123
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__54dce0a96de539fdb0aee97c6c52134eb1f980daed8de2243d3ba05cde418eca)
                check_type(argname="argument full_backup_after_days", value=full_backup_after_days, expected_type=type_hints["full_backup_after_days"])
                check_type(argname="argument backup_channel_count", value=backup_channel_count, expected_type=type_hints["backup_channel_count"])
                check_type(argname="argument backup_node_host_name", value=backup_node_host_name, expected_type=type_hints["backup_node_host_name"])
                check_type(argname="argument full_backup_after_schedule_expression", value=full_backup_after_schedule_expression, expected_type=type_hints["full_backup_after_schedule_expression"])
                check_type(argname="argument log_backup_frequency_in_minutes", value=log_backup_frequency_in_minutes, expected_type=type_hints["log_backup_frequency_in_minutes"])
                check_type(argname="argument log_retention_on_host_in_hours", value=log_retention_on_host_in_hours, expected_type=type_hints["log_retention_on_host_in_hours"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "full_backup_after_days": full_backup_after_days,
            }
            if backup_channel_count is not None:
                self._values["backup_channel_count"] = backup_channel_count
            if backup_node_host_name is not None:
                self._values["backup_node_host_name"] = backup_node_host_name
            if full_backup_after_schedule_expression is not None:
                self._values["full_backup_after_schedule_expression"] = full_backup_after_schedule_expression
            if log_backup_frequency_in_minutes is not None:
                self._values["log_backup_frequency_in_minutes"] = log_backup_frequency_in_minutes
            if log_retention_on_host_in_hours is not None:
                self._values["log_retention_on_host_in_hours"] = log_retention_on_host_in_hours

        @builtins.property
        def full_backup_after_days(self) -> jsii.Number:
            '''Threshold, in days, that decides whether a backup job takes a full or an incremental backup.

            A full backup is taken when the target's most recent full backup is older than this many days.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourcetarget-oracledbdatabasetargetconfiguration.html#cfn-backupexternal-resourcetarget-oracledbdatabasetargetconfiguration-fullbackupafterdays
            '''
            result = self._values.get("full_backup_after_days")
            assert result is not None, "Required property 'full_backup_after_days' is missing"
            return typing.cast(jsii.Number, result)

        @builtins.property
        def backup_channel_count(self) -> typing.Optional[jsii.Number]:
            '''Number of parallel channels to use for the backup.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourcetarget-oracledbdatabasetargetconfiguration.html#cfn-backupexternal-resourcetarget-oracledbdatabasetargetconfiguration-backupchannelcount
            '''
            result = self._values.get("backup_channel_count")
            return typing.cast(typing.Optional[jsii.Number], result)

        @builtins.property
        def backup_node_host_name(self) -> typing.Optional[builtins.str]:
            '''Hostname of the node to use as the backup leader.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourcetarget-oracledbdatabasetargetconfiguration.html#cfn-backupexternal-resourcetarget-oracledbdatabasetargetconfiguration-backupnodehostname
            '''
            result = self._values.get("backup_node_host_name")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def full_backup_after_schedule_expression(
            self,
        ) -> typing.Optional[builtins.str]:
            '''Optional cron expression that also forces a full backup when no full backup has been taken since it last matched.

            Evaluated alongside FullBackupAfterDays. Only cron expressions are supported, e.g. cron(0 3 ? * SUN *).

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourcetarget-oracledbdatabasetargetconfiguration.html#cfn-backupexternal-resourcetarget-oracledbdatabasetargetconfiguration-fullbackupafterscheduleexpression
            '''
            result = self._values.get("full_backup_after_schedule_expression")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def log_backup_frequency_in_minutes(self) -> typing.Optional[jsii.Number]:
            '''If log backup is enabled, the frequency for log backup in minutes.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourcetarget-oracledbdatabasetargetconfiguration.html#cfn-backupexternal-resourcetarget-oracledbdatabasetargetconfiguration-logbackupfrequencyinminutes
            '''
            result = self._values.get("log_backup_frequency_in_minutes")
            return typing.cast(typing.Optional[jsii.Number], result)

        @builtins.property
        def log_retention_on_host_in_hours(self) -> typing.Optional[jsii.Number]:
            '''The log retention period for the host in hours.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourcetarget-oracledbdatabasetargetconfiguration.html#cfn-backupexternal-resourcetarget-oracledbdatabasetargetconfiguration-logretentiononhostinhours
            '''
            result = self._values.get("log_retention_on_host_in_hours")
            return typing.cast(typing.Optional[jsii.Number], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "OracledbDatabaseTargetConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_backupexternal.CfnResourceTarget.PostBackupScriptProperty",
        jsii_struct_bases=[],
        name_mapping={
            "script_path": "scriptPath",
            "script_params": "scriptParams",
            "timeout_in_minutes": "timeoutInMinutes",
        },
    )
    class PostBackupScriptProperty:
        def __init__(
            self,
            *,
            script_path: builtins.str,
            script_params: typing.Optional[builtins.str] = None,
            timeout_in_minutes: typing.Optional[jsii.Number] = None,
        ) -> None:
            '''A script to run after a backup.

            :param script_path: A relative path to a script within the user_scripts folder in the agent installation directory on the server.
            :param script_params: Parameters passed to the script.
            :param timeout_in_minutes: The timeout for the script in minutes.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourcetarget-postbackupscript.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_backupexternal as backupexternal
                
                post_backup_script_property = backupexternal.CfnResourceTarget.PostBackupScriptProperty(
                    script_path="scriptPath",
                
                    # the properties below are optional
                    script_params="scriptParams",
                    timeout_in_minutes=123
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__377748f1a3ed271eb023f4511b991ef438a3387e0e388636c368994a692c9718)
                check_type(argname="argument script_path", value=script_path, expected_type=type_hints["script_path"])
                check_type(argname="argument script_params", value=script_params, expected_type=type_hints["script_params"])
                check_type(argname="argument timeout_in_minutes", value=timeout_in_minutes, expected_type=type_hints["timeout_in_minutes"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "script_path": script_path,
            }
            if script_params is not None:
                self._values["script_params"] = script_params
            if timeout_in_minutes is not None:
                self._values["timeout_in_minutes"] = timeout_in_minutes

        @builtins.property
        def script_path(self) -> builtins.str:
            '''A relative path to a script within the user_scripts folder in the agent installation directory on the server.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourcetarget-postbackupscript.html#cfn-backupexternal-resourcetarget-postbackupscript-scriptpath
            '''
            result = self._values.get("script_path")
            assert result is not None, "Required property 'script_path' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def script_params(self) -> typing.Optional[builtins.str]:
            '''Parameters passed to the script.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourcetarget-postbackupscript.html#cfn-backupexternal-resourcetarget-postbackupscript-scriptparams
            '''
            result = self._values.get("script_params")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def timeout_in_minutes(self) -> typing.Optional[jsii.Number]:
            '''The timeout for the script in minutes.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourcetarget-postbackupscript.html#cfn-backupexternal-resourcetarget-postbackupscript-timeoutinminutes
            '''
            result = self._values.get("timeout_in_minutes")
            return typing.cast(typing.Optional[jsii.Number], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "PostBackupScriptProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_backupexternal.CfnResourceTarget.PreBackupScriptProperty",
        jsii_struct_bases=[],
        name_mapping={
            "continue_backup_on_script_failure": "continueBackupOnScriptFailure",
            "script_path": "scriptPath",
            "script_params": "scriptParams",
            "timeout_in_minutes": "timeoutInMinutes",
        },
    )
    class PreBackupScriptProperty:
        def __init__(
            self,
            *,
            continue_backup_on_script_failure: typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"],
            script_path: builtins.str,
            script_params: typing.Optional[builtins.str] = None,
            timeout_in_minutes: typing.Optional[jsii.Number] = None,
        ) -> None:
            '''A script to run before a backup.

            :param continue_backup_on_script_failure: Whether to continue the backup even if the pre-backup script fails.
            :param script_path: A relative path to a script within the user_scripts folder in the agent installation directory on the server.
            :param script_params: Parameters passed to the script.
            :param timeout_in_minutes: The timeout for the script in minutes.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourcetarget-prebackupscript.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_backupexternal as backupexternal
                
                pre_backup_script_property = backupexternal.CfnResourceTarget.PreBackupScriptProperty(
                    continue_backup_on_script_failure=False,
                    script_path="scriptPath",
                
                    # the properties below are optional
                    script_params="scriptParams",
                    timeout_in_minutes=123
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__dfa40fd52465a444227743b070c586f20fd607e35f21634f43b5caddba1ca4f6)
                check_type(argname="argument continue_backup_on_script_failure", value=continue_backup_on_script_failure, expected_type=type_hints["continue_backup_on_script_failure"])
                check_type(argname="argument script_path", value=script_path, expected_type=type_hints["script_path"])
                check_type(argname="argument script_params", value=script_params, expected_type=type_hints["script_params"])
                check_type(argname="argument timeout_in_minutes", value=timeout_in_minutes, expected_type=type_hints["timeout_in_minutes"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "continue_backup_on_script_failure": continue_backup_on_script_failure,
                "script_path": script_path,
            }
            if script_params is not None:
                self._values["script_params"] = script_params
            if timeout_in_minutes is not None:
                self._values["timeout_in_minutes"] = timeout_in_minutes

        @builtins.property
        def continue_backup_on_script_failure(
            self,
        ) -> typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]:
            '''Whether to continue the backup even if the pre-backup script fails.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourcetarget-prebackupscript.html#cfn-backupexternal-resourcetarget-prebackupscript-continuebackuponscriptfailure
            '''
            result = self._values.get("continue_backup_on_script_failure")
            assert result is not None, "Required property 'continue_backup_on_script_failure' is missing"
            return typing.cast(typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"], result)

        @builtins.property
        def script_path(self) -> builtins.str:
            '''A relative path to a script within the user_scripts folder in the agent installation directory on the server.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourcetarget-prebackupscript.html#cfn-backupexternal-resourcetarget-prebackupscript-scriptpath
            '''
            result = self._values.get("script_path")
            assert result is not None, "Required property 'script_path' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def script_params(self) -> typing.Optional[builtins.str]:
            '''Parameters passed to the script.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourcetarget-prebackupscript.html#cfn-backupexternal-resourcetarget-prebackupscript-scriptparams
            '''
            result = self._values.get("script_params")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def timeout_in_minutes(self) -> typing.Optional[jsii.Number]:
            '''The timeout for the script in minutes.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourcetarget-prebackupscript.html#cfn-backupexternal-resourcetarget-prebackupscript-timeoutinminutes
            '''
            result = self._values.get("timeout_in_minutes")
            return typing.cast(typing.Optional[jsii.Number], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "PreBackupScriptProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_backupexternal.CfnResourceTarget.ResourceTargetConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={
            "mssql_database": "mssqlDatabase",
            "nas_filesystem": "nasFilesystem",
            "oracledb_database": "oracledbDatabase",
            "server_filesystem": "serverFilesystem",
            "vmware_vm": "vmwareVm",
        },
    )
    class ResourceTargetConfigurationProperty:
        def __init__(
            self,
            *,
            mssql_database: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnResourceTarget.MssqlDatabaseTargetConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            nas_filesystem: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnResourceTarget.NasFilesystemTargetConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            oracledb_database: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnResourceTarget.OracledbDatabaseTargetConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            server_filesystem: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnResourceTarget.ServerFilesystemTargetConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            vmware_vm: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnResourceTarget.VmwareVmTargetConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''Per-target-type backup configuration.

            Exactly one member is set, matching TargetType.

            :param mssql_database: Target configuration for Microsoft SQL Server database targets.
            :param nas_filesystem: Target configuration for NAS filesystem targets.
            :param oracledb_database: Target configuration for Oracle Database targets.
            :param server_filesystem: Target configuration for server filesystem targets.
            :param vmware_vm: Target configuration for VMware VM targets.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourcetarget-resourcetargetconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_backupexternal as backupexternal
                
                resource_target_configuration_property = backupexternal.CfnResourceTarget.ResourceTargetConfigurationProperty(
                    mssql_database=backupexternal.CfnResourceTarget.MssqlDatabaseTargetConfigurationProperty(
                        full_backup_after_days=123,
                        is_copy_only_full=False,
                
                        # the properties below are optional
                        backup_stream_count=123,
                        full_backup_after_schedule_expression="fullBackupAfterScheduleExpression",
                        log_backup_frequency_in_minutes=123
                    ),
                    nas_filesystem=backupexternal.CfnResourceTarget.NasFilesystemTargetConfigurationProperty(
                        allow_unencrypted_data_transfer=False
                    ),
                    oracledb_database=backupexternal.CfnResourceTarget.OracledbDatabaseTargetConfigurationProperty(
                        full_backup_after_days=123,
                
                        # the properties below are optional
                        backup_channel_count=123,
                        backup_node_host_name="backupNodeHostName",
                        full_backup_after_schedule_expression="fullBackupAfterScheduleExpression",
                        log_backup_frequency_in_minutes=123,
                        log_retention_on_host_in_hours=123
                    ),
                    server_filesystem=backupexternal.CfnResourceTarget.ServerFilesystemTargetConfigurationProperty(
                        backup_consistency="backupConsistency",
                        post_backup_script=backupexternal.CfnResourceTarget.PostBackupScriptProperty(
                            script_path="scriptPath",
                
                            # the properties below are optional
                            script_params="scriptParams",
                            timeout_in_minutes=123
                        ),
                        pre_backup_script=backupexternal.CfnResourceTarget.PreBackupScriptProperty(
                            continue_backup_on_script_failure=False,
                            script_path="scriptPath",
                
                            # the properties below are optional
                            script_params="scriptParams",
                            timeout_in_minutes=123
                        )
                    ),
                    vmware_vm=backupexternal.CfnResourceTarget.VmwareVmTargetConfigurationProperty(
                        backup_consistency="backupConsistency"
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__7a9a92a00a77c86655efd86179333090c084008c75d0e856888e88d622be4dc4)
                check_type(argname="argument mssql_database", value=mssql_database, expected_type=type_hints["mssql_database"])
                check_type(argname="argument nas_filesystem", value=nas_filesystem, expected_type=type_hints["nas_filesystem"])
                check_type(argname="argument oracledb_database", value=oracledb_database, expected_type=type_hints["oracledb_database"])
                check_type(argname="argument server_filesystem", value=server_filesystem, expected_type=type_hints["server_filesystem"])
                check_type(argname="argument vmware_vm", value=vmware_vm, expected_type=type_hints["vmware_vm"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if mssql_database is not None:
                self._values["mssql_database"] = mssql_database
            if nas_filesystem is not None:
                self._values["nas_filesystem"] = nas_filesystem
            if oracledb_database is not None:
                self._values["oracledb_database"] = oracledb_database
            if server_filesystem is not None:
                self._values["server_filesystem"] = server_filesystem
            if vmware_vm is not None:
                self._values["vmware_vm"] = vmware_vm

        @builtins.property
        def mssql_database(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceTarget.MssqlDatabaseTargetConfigurationProperty"]]:
            '''Target configuration for Microsoft SQL Server database targets.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourcetarget-resourcetargetconfiguration.html#cfn-backupexternal-resourcetarget-resourcetargetconfiguration-mssqldatabase
            '''
            result = self._values.get("mssql_database")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceTarget.MssqlDatabaseTargetConfigurationProperty"]], result)

        @builtins.property
        def nas_filesystem(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceTarget.NasFilesystemTargetConfigurationProperty"]]:
            '''Target configuration for NAS filesystem targets.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourcetarget-resourcetargetconfiguration.html#cfn-backupexternal-resourcetarget-resourcetargetconfiguration-nasfilesystem
            '''
            result = self._values.get("nas_filesystem")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceTarget.NasFilesystemTargetConfigurationProperty"]], result)

        @builtins.property
        def oracledb_database(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceTarget.OracledbDatabaseTargetConfigurationProperty"]]:
            '''Target configuration for Oracle Database targets.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourcetarget-resourcetargetconfiguration.html#cfn-backupexternal-resourcetarget-resourcetargetconfiguration-oracledbdatabase
            '''
            result = self._values.get("oracledb_database")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceTarget.OracledbDatabaseTargetConfigurationProperty"]], result)

        @builtins.property
        def server_filesystem(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceTarget.ServerFilesystemTargetConfigurationProperty"]]:
            '''Target configuration for server filesystem targets.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourcetarget-resourcetargetconfiguration.html#cfn-backupexternal-resourcetarget-resourcetargetconfiguration-serverfilesystem
            '''
            result = self._values.get("server_filesystem")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceTarget.ServerFilesystemTargetConfigurationProperty"]], result)

        @builtins.property
        def vmware_vm(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceTarget.VmwareVmTargetConfigurationProperty"]]:
            '''Target configuration for VMware VM targets.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourcetarget-resourcetargetconfiguration.html#cfn-backupexternal-resourcetarget-resourcetargetconfiguration-vmwarevm
            '''
            result = self._values.get("vmware_vm")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceTarget.VmwareVmTargetConfigurationProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "ResourceTargetConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_backupexternal.CfnResourceTarget.ServerFilesystemTargetConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={
            "backup_consistency": "backupConsistency",
            "post_backup_script": "postBackupScript",
            "pre_backup_script": "preBackupScript",
        },
    )
    class ServerFilesystemTargetConfigurationProperty:
        def __init__(
            self,
            *,
            backup_consistency: typing.Optional[builtins.str] = None,
            post_backup_script: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnResourceTarget.PostBackupScriptProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            pre_backup_script: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnResourceTarget.PreBackupScriptProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''Target configuration for server filesystem targets.

            :param backup_consistency: The backup consistency level to use for server filesystem targets.
            :param post_backup_script: A script to run after a backup.
            :param pre_backup_script: A script to run before a backup.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourcetarget-serverfilesystemtargetconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_backupexternal as backupexternal
                
                server_filesystem_target_configuration_property = backupexternal.CfnResourceTarget.ServerFilesystemTargetConfigurationProperty(
                    backup_consistency="backupConsistency",
                    post_backup_script=backupexternal.CfnResourceTarget.PostBackupScriptProperty(
                        script_path="scriptPath",
                
                        # the properties below are optional
                        script_params="scriptParams",
                        timeout_in_minutes=123
                    ),
                    pre_backup_script=backupexternal.CfnResourceTarget.PreBackupScriptProperty(
                        continue_backup_on_script_failure=False,
                        script_path="scriptPath",
                
                        # the properties below are optional
                        script_params="scriptParams",
                        timeout_in_minutes=123
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__2031bc6c7e5c7a6dd84db65f0762e9d43b60c66fc1bc36ef3a7aa18fb368be2f)
                check_type(argname="argument backup_consistency", value=backup_consistency, expected_type=type_hints["backup_consistency"])
                check_type(argname="argument post_backup_script", value=post_backup_script, expected_type=type_hints["post_backup_script"])
                check_type(argname="argument pre_backup_script", value=pre_backup_script, expected_type=type_hints["pre_backup_script"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if backup_consistency is not None:
                self._values["backup_consistency"] = backup_consistency
            if post_backup_script is not None:
                self._values["post_backup_script"] = post_backup_script
            if pre_backup_script is not None:
                self._values["pre_backup_script"] = pre_backup_script

        @builtins.property
        def backup_consistency(self) -> typing.Optional[builtins.str]:
            '''The backup consistency level to use for server filesystem targets.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourcetarget-serverfilesystemtargetconfiguration.html#cfn-backupexternal-resourcetarget-serverfilesystemtargetconfiguration-backupconsistency
            '''
            result = self._values.get("backup_consistency")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def post_backup_script(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceTarget.PostBackupScriptProperty"]]:
            '''A script to run after a backup.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourcetarget-serverfilesystemtargetconfiguration.html#cfn-backupexternal-resourcetarget-serverfilesystemtargetconfiguration-postbackupscript
            '''
            result = self._values.get("post_backup_script")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceTarget.PostBackupScriptProperty"]], result)

        @builtins.property
        def pre_backup_script(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceTarget.PreBackupScriptProperty"]]:
            '''A script to run before a backup.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourcetarget-serverfilesystemtargetconfiguration.html#cfn-backupexternal-resourcetarget-serverfilesystemtargetconfiguration-prebackupscript
            '''
            result = self._values.get("pre_backup_script")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceTarget.PreBackupScriptProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "ServerFilesystemTargetConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_backupexternal.CfnResourceTarget.VmwareVmTargetConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={"backup_consistency": "backupConsistency"},
    )
    class VmwareVmTargetConfigurationProperty:
        def __init__(
            self,
            *,
            backup_consistency: typing.Optional[builtins.str] = None,
        ) -> None:
            '''Target configuration for VMware VM targets.

            :param backup_consistency: The backup consistency level to use for VMware VM targets.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourcetarget-vmwarevmtargetconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_backupexternal as backupexternal
                
                vmware_vm_target_configuration_property = backupexternal.CfnResourceTarget.VmwareVmTargetConfigurationProperty(
                    backup_consistency="backupConsistency"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__045e02fd2ce32074d346c3cff9b92cdeb7c5a10bfe256dde084fb30289c4841b)
                check_type(argname="argument backup_consistency", value=backup_consistency, expected_type=type_hints["backup_consistency"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if backup_consistency is not None:
                self._values["backup_consistency"] = backup_consistency

        @builtins.property
        def backup_consistency(self) -> typing.Optional[builtins.str]:
            '''The backup consistency level to use for VMware VM targets.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-backupexternal-resourcetarget-vmwarevmtargetconfiguration.html#cfn-backupexternal-resourcetarget-vmwarevmtargetconfiguration-backupconsistency
            '''
            result = self._values.get("backup_consistency")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "VmwareVmTargetConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_backupexternal.CfnResourceTargetProps",
    jsii_struct_bases=[],
    name_mapping={
        "arn": "arn",
        "name": "name",
        "tags": "tags",
        "target_configuration": "targetConfiguration",
        "target_configuration_source": "targetConfigurationSource",
    },
)
class CfnResourceTargetProps:
    def __init__(
        self,
        *,
        arn: builtins.str,
        name: typing.Optional[builtins.str] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
        target_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnResourceTarget.ResourceTargetConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        target_configuration_source: typing.Optional[builtins.str] = None,
    ) -> None:
        '''Properties for defining a ``CfnResourceTarget``.

        :param arn: The ARN of the resource target. Supplied to adopt an existing discovered target.
        :param name: A customer-assigned name for the resource target.
        :param tags: The tags associated with the resource target.
        :param target_configuration: Per-target-type backup configuration. Exactly one member is set, matching TargetType.
        :param target_configuration_source: Whether the target's backup configuration is inherited from its provider or set on the target itself.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-backupexternal-resourcetarget.html
        :exampleMetadata: fixture=_generated

        Example::

            from aws_cdk import CfnTag
            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_backupexternal as backupexternal
            
            cfn_resource_target_props = backupexternal.CfnResourceTargetProps(
                arn="arn",
            
                # the properties below are optional
                name="name",
                tags=[CfnTag(
                    key="key",
                    value="value"
                )],
                target_configuration=backupexternal.CfnResourceTarget.ResourceTargetConfigurationProperty(
                    mssql_database=backupexternal.CfnResourceTarget.MssqlDatabaseTargetConfigurationProperty(
                        full_backup_after_days=123,
                        is_copy_only_full=False,
            
                        # the properties below are optional
                        backup_stream_count=123,
                        full_backup_after_schedule_expression="fullBackupAfterScheduleExpression",
                        log_backup_frequency_in_minutes=123
                    ),
                    nas_filesystem=backupexternal.CfnResourceTarget.NasFilesystemTargetConfigurationProperty(
                        allow_unencrypted_data_transfer=False
                    ),
                    oracledb_database=backupexternal.CfnResourceTarget.OracledbDatabaseTargetConfigurationProperty(
                        full_backup_after_days=123,
            
                        # the properties below are optional
                        backup_channel_count=123,
                        backup_node_host_name="backupNodeHostName",
                        full_backup_after_schedule_expression="fullBackupAfterScheduleExpression",
                        log_backup_frequency_in_minutes=123,
                        log_retention_on_host_in_hours=123
                    ),
                    server_filesystem=backupexternal.CfnResourceTarget.ServerFilesystemTargetConfigurationProperty(
                        backup_consistency="backupConsistency",
                        post_backup_script=backupexternal.CfnResourceTarget.PostBackupScriptProperty(
                            script_path="scriptPath",
            
                            # the properties below are optional
                            script_params="scriptParams",
                            timeout_in_minutes=123
                        ),
                        pre_backup_script=backupexternal.CfnResourceTarget.PreBackupScriptProperty(
                            continue_backup_on_script_failure=False,
                            script_path="scriptPath",
            
                            # the properties below are optional
                            script_params="scriptParams",
                            timeout_in_minutes=123
                        )
                    ),
                    vmware_vm=backupexternal.CfnResourceTarget.VmwareVmTargetConfigurationProperty(
                        backup_consistency="backupConsistency"
                    )
                ),
                target_configuration_source="targetConfigurationSource"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__85eafbc9043c09359d747d53f7f84a535d6e5a4285bd5326ed8fba80b1787fb8)
            check_type(argname="argument arn", value=arn, expected_type=type_hints["arn"])
            check_type(argname="argument name", value=name, expected_type=type_hints["name"])
            check_type(argname="argument tags", value=tags, expected_type=type_hints["tags"])
            check_type(argname="argument target_configuration", value=target_configuration, expected_type=type_hints["target_configuration"])
            check_type(argname="argument target_configuration_source", value=target_configuration_source, expected_type=type_hints["target_configuration_source"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "arn": arn,
        }
        if name is not None:
            self._values["name"] = name
        if tags is not None:
            self._values["tags"] = tags
        if target_configuration is not None:
            self._values["target_configuration"] = target_configuration
        if target_configuration_source is not None:
            self._values["target_configuration_source"] = target_configuration_source

    @builtins.property
    def arn(self) -> builtins.str:
        '''The ARN of the resource target.

        Supplied to adopt an existing discovered target.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-backupexternal-resourcetarget.html#cfn-backupexternal-resourcetarget-arn
        '''
        result = self._values.get("arn")
        assert result is not None, "Required property 'arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def name(self) -> typing.Optional[builtins.str]:
        '''A customer-assigned name for the resource target.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-backupexternal-resourcetarget.html#cfn-backupexternal-resourcetarget-name
        '''
        result = self._values.get("name")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''The tags associated with the resource target.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-backupexternal-resourcetarget.html#cfn-backupexternal-resourcetarget-tags
        '''
        result = self._values.get("tags")
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], result)

    @builtins.property
    def target_configuration(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceTarget.ResourceTargetConfigurationProperty"]]:
        '''Per-target-type backup configuration.

        Exactly one member is set, matching TargetType.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-backupexternal-resourcetarget.html#cfn-backupexternal-resourcetarget-targetconfiguration
        '''
        result = self._values.get("target_configuration")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnResourceTarget.ResourceTargetConfigurationProperty"]], result)

    @builtins.property
    def target_configuration_source(self) -> typing.Optional[builtins.str]:
        '''Whether the target's backup configuration is inherited from its provider or set on the target itself.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-backupexternal-resourcetarget.html#cfn-backupexternal-resourcetarget-targetconfigurationsource
        '''
        result = self._values.get("target_configuration_source")
        return typing.cast(typing.Optional[builtins.str], result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnResourceTargetProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


__all__ = [
    "CfnAppliance",
    "CfnApplianceNode",
    "CfnApplianceNodeProps",
    "CfnApplianceProps",
    "CfnResourceProvider",
    "CfnResourceProviderProps",
    "CfnResourceTarget",
    "CfnResourceTargetProps",
]

publication.publish()

def _typecheckingstub__d811e99adc98b61ac391d2fc628c1c1495834394bea466eb724b8b518d0b85ae(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    appliance_iam_role_arn: builtins.str,
    appliance_name: builtins.str,
    environment_type: builtins.str,
    network_configuration: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnAppliance.NetworkConfigurationProperty, typing.Dict[builtins.str, typing.Any]]],
    node_fault_tolerance: jsii.Number,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__4800d1895d55f712b2a67b68c9bb961f1abd3b9785d1542080890b3206cb70a0(
    resource: _aws_backupexternal_efe12b82.IApplianceRef,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__23e3f94d8f5a10b80927eb7f0043364a1f22de58990d60ca5d320e07472b4a29(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__a42a205c89b974203ad24ba5d23660a2c00e223a90edf37b5bba8cb1a657c9bb(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f71cfa1ce8c704e5a8a0fc35c8e918b2476bef8dfe5fea204c3ba41721398155(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__63297d30a5c27cb4d812ee5fb94f811915df56d0e08ccd8baa8475f269afbb71(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__a65f79676d29547da30fc07acedd34c79a866f9ff1730c2f173c4d2b60d64481(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f148c83e7d1fc844f690e810c341b135cf98c4cc78221433fd36984cc735590a(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__1c5bdcda5fbe9dfaa9a3706609345c65474d32eaf563df76a3c942f498ecc86f(
    value: typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnAppliance.NetworkConfigurationProperty],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__2663ad03caa39af965974ab2e2848347ed2e8f46335193c6339f2834268220e3(
    value: jsii.Number,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__690bb287ba180fe8128bca903aba86293cdd97570a87c409efc07c635682cdbb(
    value: typing.Optional[typing.List[_aws_cdk_0cae9daa.CfnTag]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__dd6ac186fdd0dc8cbff77437117e35cac816be94b3cee0b45380c0972576d0c7(
    *,
    subnet_gateway: builtins.str,
    subnet_mask: builtins.str,
    dns_servers: typing.Optional[typing.Sequence[builtins.str]] = None,
    domain_name: typing.Optional[builtins.str] = None,
    ntp_servers: typing.Optional[typing.Sequence[builtins.str]] = None,
    search_domains: typing.Optional[typing.Sequence[builtins.str]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__afa4c626e4408218fee9f7a49efc87612bf142243992bd29c59e31db72967684(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    appliance_arn: builtins.str,
    instance_id: builtins.str,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__1c9d9636f6103a6e548b0e422bfbf8b1ff07f5ce054604ca798c83a88053ef0a(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__4a5fdc1816e00edd6fee94f0086c961a2ba3b48b1360cb9152a0860b0267f413(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f54801b0d72dbc1500cad98f79a0b02c1308c87bc0027d316a21e9a309868808(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__eec67e825b44379b3f2e834731c3e4fed2531fb60a7621e4bf8416b2c495a66c(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__95e6ec6b1ce70b2da6df26bb9cc2e64cde8886ccf02ae84e192a530b643cf655(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__572b6a637293c44e90a891b23197ff79ea1bd24f52234287655192499f41d7ce(
    value: typing.Optional[typing.List[_aws_cdk_0cae9daa.CfnTag]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__eaa76a04996c8422cc96648285ee85e568cd1a91b80c45e27e9bb144e429a200(
    *,
    appliance_arn: builtins.str,
    instance_id: builtins.str,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__6a8a34b8c300cdffa6a433247297ceffbf319e7a23c968ae7f26c49a091ae9aa(
    *,
    appliance_iam_role_arn: builtins.str,
    appliance_name: builtins.str,
    environment_type: builtins.str,
    network_configuration: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnAppliance.NetworkConfigurationProperty, typing.Dict[builtins.str, typing.Any]]],
    node_fault_tolerance: jsii.Number,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__92e1d7682b7b23076e68a454b5d66f214b6cf2abd038b37ddbc40157b3d681f3(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    appliance_arn: builtins.str,
    provider_configuration: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnResourceProvider.ResourceProviderConfigurationProperty, typing.Dict[builtins.str, typing.Any]]],
    provider_type: builtins.str,
    target_configuration: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnResourceProvider.ResourceTargetConfigurationsProperty, typing.Dict[builtins.str, typing.Any]]],
    auto_delete_not_found_targets_after_days: typing.Optional[jsii.Number] = None,
    name: typing.Optional[builtins.str] = None,
    secret_configuration_arn: typing.Optional[builtins.str] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
    target_tag_keys_to_sync: typing.Optional[typing.Sequence[builtins.str]] = None,
    target_tags_on_create: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]], _aws_cdk_0cae9daa.IResolvable]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3eba823ddfcc89ca64198f75a6ff740b7856fae60bfaf5c7097b90087f688c4a(
    resource: _aws_backupexternal_efe12b82.IResourceProviderRef,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e31348ffbd60d590b09ffb6ddd9d65618f46502674b80d1ea604be000c043668(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__5e094a33920919c008f247d89870537b579f281836368740a2b7c8b5db294fd6(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__588b40433081c967d51e2a00a613cc8e1f6e59b154773b9f4897d572da7a7bee(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e54873f30bee35076c714e087bcc04b3e17b74f95ec24cccf9a68a0acc5afd7e(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__9503c789fb72368b241aff37ae239d2fe6bc002c4473e71c44ad1bef592d2d8e(
    value: typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnResourceProvider.ResourceProviderConfigurationProperty],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__a766955efb9185ee0119565293f92cd3c4c2f81b4893554b7e29c2487776dfd5(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__307e9d5c4362e31ffe6b0dc1cab1eeb06eb190d2e9710bb4f7eae7a183a169d9(
    value: typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnResourceProvider.ResourceTargetConfigurationsProperty],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__38074335e84235b195ffe6aa69a5270223d43be27415076fa88dd852cdf5d7c0(
    value: typing.Optional[jsii.Number],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__91ccdc3b2f5f259b2776762504ad47e3398db9a2524e32ecea8f6b87ed983cf7(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__0b8f4a392ab99b2d7a62575a23546e336cf8a880698f0a2d03e601c2a29e76c6(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__7a2819fa721ba94d8eea1e12c5a22a96cc9335683115480e7a7ff5107d0a3383(
    value: typing.Optional[typing.List[_aws_cdk_0cae9daa.CfnTag]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__17c59150244824b39b30ba24a00ad5ed7ac12977cbd65b72b46f4c0b8033d02b(
    value: typing.Optional[typing.List[builtins.str]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__7d9e824d2f3bcb359610a196f12462dec5bf9bc7314fdfd02858bf3b3d2ad51d(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.List[typing.Union[_aws_cdk_0cae9daa.CfnTag, _aws_cdk_0cae9daa.IResolvable]]]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__540db3b7ee09abff57bd37daa7508bf8c0a262423242693e10db96aa86a7b67a(
    *,
    full_backup_after_days: jsii.Number,
    is_copy_only_full: typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable],
    backup_stream_count: typing.Optional[jsii.Number] = None,
    full_backup_after_schedule_expression: typing.Optional[builtins.str] = None,
    log_backup_frequency_in_minutes: typing.Optional[jsii.Number] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__d6c6a3c7514607d46ae8c0c8fc5215d335a05eee7d95f26862dc1b06d2db6ef9(
    *,
    endpoint: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__968289311d0cfb7fd17b657647c728b857c9e74b0858310f3b9e5d0ae87be3d8(
    *,
    allow_unencrypted_data_transfer: typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__70cb9472e1eb9cd6b327cf93d74b89896dd80a2f35cc2f2585a10c940ebf392d(
    *,
    protocol: builtins.str,
    share_path: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__87316146b85eb0fb70206042de24ebea49ddbe0fdd46b6b4a2027e867b1760a4(
    *,
    endpoint: builtins.str,
    alternative_endpoint: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__cefeec5ae180de7e2f3b75e8fbb2a75e28f9396326d0799b4c82f0b9fd2f4c7a(
    *,
    full_backup_after_days: jsii.Number,
    backup_channel_count: typing.Optional[jsii.Number] = None,
    backup_node_host_name: typing.Optional[builtins.str] = None,
    full_backup_after_schedule_expression: typing.Optional[builtins.str] = None,
    log_backup_frequency_in_minutes: typing.Optional[jsii.Number] = None,
    log_retention_on_host_in_hours: typing.Optional[jsii.Number] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__0f1944389c7bbba3458734752925d6d889299141032af8e80d3eccf90a246b49(
    *,
    endpoint: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__8f459372775e38254857823d5e284528154e5fa62cb43be5f2ed4ae19435e806(
    *,
    script_path: builtins.str,
    script_params: typing.Optional[builtins.str] = None,
    timeout_in_minutes: typing.Optional[jsii.Number] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e4772b80532a1aa4de35b5f5160ffeaacb328ee2a1b565043815fca780d38ae0(
    *,
    continue_backup_on_script_failure: typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable],
    script_path: builtins.str,
    script_params: typing.Optional[builtins.str] = None,
    timeout_in_minutes: typing.Optional[jsii.Number] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__2d5f242378aac9a45ab80261ad46baef4dbd9ce289e2b7dfc567391b171b1891(
    *,
    mssql_server: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnResourceProvider.MssqlServerConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    nas_share: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnResourceProvider.NasShareConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    oracledb_cluster: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnResourceProvider.OracledbClusterConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    oracledb_server: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnResourceProvider.OracledbServerConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    server_host: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnResourceProvider.ServerHostConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    vmware_esxi: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnResourceProvider.VmwareEsxiConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    vmware_vcenter: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnResourceProvider.VmwareVcenterConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__00b6a6bf40fc95b9c95370b99cd9b2fa104da31b3d7555950d9b040b575de5d3(
    *,
    mssql_database: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnResourceProvider.MssqlDatabaseTargetConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    nas_filesystem: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnResourceProvider.NasFilesystemTargetConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    oracledb_database: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnResourceProvider.OracledbDatabaseTargetConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    server_filesystem: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnResourceProvider.ServerFilesystemTargetConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    vmware_vm: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnResourceProvider.VmwareVmTargetConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__548299e70122bd2162cf1f5954456b8e9b3fe244c2e6f7431411d1f676374534(
    *,
    backup_consistency: typing.Optional[builtins.str] = None,
    post_backup_script: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnResourceProvider.PostBackupScriptProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    pre_backup_script: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnResourceProvider.PreBackupScriptProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__1c5be95c7e0de9f7540c324ac1fc894f8b9989211915e493badd7fd9970e45a4(
    *,
    endpoint: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f45bedce3f6117296968c66fe6a507d5da7b6824bb70ec3cdef45fbef59f3252(
    *,
    endpoint: builtins.str,
    max_concurrent_streams_per_datastore: typing.Optional[jsii.Number] = None,
    min_free_datastore_space_for_backup_gb: typing.Optional[jsii.Number] = None,
    min_free_datastore_space_for_backup_percentage: typing.Optional[jsii.Number] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f00223e1e9d28b73eda5a17d973993c5e56e0ba06815850f28680be5ee24087b(
    *,
    endpoint: builtins.str,
    max_concurrent_streams_per_datastore: typing.Optional[jsii.Number] = None,
    max_concurrent_vm_backups: typing.Optional[jsii.Number] = None,
    min_free_datastore_space_for_backup_gb: typing.Optional[jsii.Number] = None,
    min_free_datastore_space_for_backup_percentage: typing.Optional[jsii.Number] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__71d4c09c825061e61990221f68599bbfc3ed6eda1a90b48fadb5d5e4a28725c0(
    *,
    backup_consistency: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__fe4604423fe65375deb03b9f6dacba340f319acb751d55ec587d84f5dd409f0e(
    *,
    appliance_arn: builtins.str,
    provider_configuration: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnResourceProvider.ResourceProviderConfigurationProperty, typing.Dict[builtins.str, typing.Any]]],
    provider_type: builtins.str,
    target_configuration: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnResourceProvider.ResourceTargetConfigurationsProperty, typing.Dict[builtins.str, typing.Any]]],
    auto_delete_not_found_targets_after_days: typing.Optional[jsii.Number] = None,
    name: typing.Optional[builtins.str] = None,
    secret_configuration_arn: typing.Optional[builtins.str] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
    target_tag_keys_to_sync: typing.Optional[typing.Sequence[builtins.str]] = None,
    target_tags_on_create: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]], _aws_cdk_0cae9daa.IResolvable]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__ecd97d7947938a045406d9f3e50e16533c5e68062b66c3d262536b06dfac72fb(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    arn: builtins.str,
    name: typing.Optional[builtins.str] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
    target_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnResourceTarget.ResourceTargetConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    target_configuration_source: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__78a4878cd66ac3d5f4e4a179cc4df37a29a21ae0ed8cc4d9f8d2c98822d6c248(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__4c3b4d29566d5612d296ff81ac5c07e2614e3a96f5fd1aba80244703dc1788af(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__a658a36d18e1e71138c89fc9f25cdd52965d402070243083e5428e4e9003a1d8(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__2d07c7e9e4399ada78ef92a718064e9fb0e5f01e97c035264d58ba8125f56139(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__8f96901e090adf7e5793edc083dee117e16bef451abd31be633b1f7e7f77f193(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__4f1ae97e0af45cd1fa79ba24bc30e9d2e47e5c0318b7231b85b3690ebc5911bc(
    value: typing.Optional[typing.List[_aws_cdk_0cae9daa.CfnTag]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__8eb856f050467fd3c6a284b4de3dc51e6b17a7f2465162289a2fa1ceadccf6cc(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnResourceTarget.ResourceTargetConfigurationProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__61d9f6a284f3a51891064a9762b9362987bfc8df27f03206ad7f1c0f5b1cd9bb(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__6eb8ce9226a07ec7179f5c3ffa57b73ae94f089ad0b41db388c2260bcf638076(
    *,
    full_backup_after_days: jsii.Number,
    is_copy_only_full: typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable],
    backup_stream_count: typing.Optional[jsii.Number] = None,
    full_backup_after_schedule_expression: typing.Optional[builtins.str] = None,
    log_backup_frequency_in_minutes: typing.Optional[jsii.Number] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__7abb1c71fa40179f33ff65fc599a30026999ca15618f41edc10c1846d4b4ec37(
    *,
    allow_unencrypted_data_transfer: typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__54dce0a96de539fdb0aee97c6c52134eb1f980daed8de2243d3ba05cde418eca(
    *,
    full_backup_after_days: jsii.Number,
    backup_channel_count: typing.Optional[jsii.Number] = None,
    backup_node_host_name: typing.Optional[builtins.str] = None,
    full_backup_after_schedule_expression: typing.Optional[builtins.str] = None,
    log_backup_frequency_in_minutes: typing.Optional[jsii.Number] = None,
    log_retention_on_host_in_hours: typing.Optional[jsii.Number] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__377748f1a3ed271eb023f4511b991ef438a3387e0e388636c368994a692c9718(
    *,
    script_path: builtins.str,
    script_params: typing.Optional[builtins.str] = None,
    timeout_in_minutes: typing.Optional[jsii.Number] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__dfa40fd52465a444227743b070c586f20fd607e35f21634f43b5caddba1ca4f6(
    *,
    continue_backup_on_script_failure: typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable],
    script_path: builtins.str,
    script_params: typing.Optional[builtins.str] = None,
    timeout_in_minutes: typing.Optional[jsii.Number] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__7a9a92a00a77c86655efd86179333090c084008c75d0e856888e88d622be4dc4(
    *,
    mssql_database: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnResourceTarget.MssqlDatabaseTargetConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    nas_filesystem: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnResourceTarget.NasFilesystemTargetConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    oracledb_database: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnResourceTarget.OracledbDatabaseTargetConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    server_filesystem: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnResourceTarget.ServerFilesystemTargetConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    vmware_vm: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnResourceTarget.VmwareVmTargetConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__2031bc6c7e5c7a6dd84db65f0762e9d43b60c66fc1bc36ef3a7aa18fb368be2f(
    *,
    backup_consistency: typing.Optional[builtins.str] = None,
    post_backup_script: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnResourceTarget.PostBackupScriptProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    pre_backup_script: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnResourceTarget.PreBackupScriptProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__045e02fd2ce32074d346c3cff9b92cdeb7c5a10bfe256dde084fb30289c4841b(
    *,
    backup_consistency: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__85eafbc9043c09359d747d53f7f84a535d6e5a4285bd5326ed8fba80b1787fb8(
    *,
    arn: builtins.str,
    name: typing.Optional[builtins.str] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
    target_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnResourceTarget.ResourceTargetConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    target_configuration_source: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass
