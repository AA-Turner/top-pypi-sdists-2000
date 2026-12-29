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


from ..._jsii import *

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

    import aws_cdk.interfaces as _interfaces_8ca7e747
    import constructs as _constructs_77d1e7e8
else:

    _constructs_77d1e7e8 = _LazyImport("constructs")
    _interfaces_8ca7e747 = _LazyImport("aws_cdk.interfaces")


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_connectcampaignsv2.CampaignReference",
    jsii_struct_bases=[],
    name_mapping={"campaign_arn": "campaignArn"},
)
class CampaignReference:
    def __init__(self, *, campaign_arn: builtins.str) -> None:
        '''A reference to a Campaign resource.

        :param campaign_arn: The Arn of the Campaign resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_connectcampaignsv2 as interfaces_connectcampaignsv2
            
            campaign_reference = interfaces_connectcampaignsv2.CampaignReference(
                campaign_arn="campaignArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__0ab3d91f30808caea4776c079a6a9d4259e089b70e2a75aae311567b18a2d861)
            check_type(argname="argument campaign_arn", value=campaign_arn, expected_type=type_hints["campaign_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "campaign_arn": campaign_arn,
        }

    @builtins.property
    def campaign_arn(self) -> builtins.str:
        '''The Arn of the Campaign resource.'''
        result = self._values.get("campaign_arn")
        assert result is not None, "Required property 'campaign_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CampaignReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_connectcampaignsv2.ICampaignRef")
class ICampaignRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Campaign.'''

    @builtins.property
    @jsii.member(jsii_name="campaignRef")
    def campaign_ref(self) -> "CampaignReference":
        '''A reference to a Campaign resource.'''
        ...


class _ICampaignRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Campaign.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_connectcampaignsv2.ICampaignRef"

    @builtins.property
    @jsii.member(jsii_name="campaignRef")
    def campaign_ref(self) -> "CampaignReference":
        '''A reference to a Campaign resource.'''
        return typing.cast("CampaignReference", jsii.get(self, "campaignRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, ICampaignRef).__jsii_proxy_class__ = lambda : _ICampaignRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_connectcampaignsv2.IInstanceIntegrationRef"
)
class IInstanceIntegrationRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a InstanceIntegration.'''

    @builtins.property
    @jsii.member(jsii_name="instanceIntegrationRef")
    def instance_integration_ref(self) -> "InstanceIntegrationReference":
        '''A reference to a InstanceIntegration resource.'''
        ...


class _IInstanceIntegrationRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a InstanceIntegration.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_connectcampaignsv2.IInstanceIntegrationRef"

    @builtins.property
    @jsii.member(jsii_name="instanceIntegrationRef")
    def instance_integration_ref(self) -> "InstanceIntegrationReference":
        '''A reference to a InstanceIntegration resource.'''
        return typing.cast("InstanceIntegrationReference", jsii.get(self, "instanceIntegrationRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IInstanceIntegrationRef).__jsii_proxy_class__ = lambda : _IInstanceIntegrationRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_connectcampaignsv2.IInstanceOnboardingRef"
)
class IInstanceOnboardingRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a InstanceOnboarding.'''

    @builtins.property
    @jsii.member(jsii_name="instanceOnboardingRef")
    def instance_onboarding_ref(self) -> "InstanceOnboardingReference":
        '''A reference to a InstanceOnboarding resource.'''
        ...


class _IInstanceOnboardingRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a InstanceOnboarding.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_connectcampaignsv2.IInstanceOnboardingRef"

    @builtins.property
    @jsii.member(jsii_name="instanceOnboardingRef")
    def instance_onboarding_ref(self) -> "InstanceOnboardingReference":
        '''A reference to a InstanceOnboarding resource.'''
        return typing.cast("InstanceOnboardingReference", jsii.get(self, "instanceOnboardingRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IInstanceOnboardingRef).__jsii_proxy_class__ = lambda : _IInstanceOnboardingRefProxy


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_connectcampaignsv2.InstanceIntegrationReference",
    jsii_struct_bases=[],
    name_mapping={
        "connect_instance_id": "connectInstanceId",
        "integration_arn": "integrationArn",
    },
)
class InstanceIntegrationReference:
    def __init__(
        self,
        *,
        connect_instance_id: builtins.str,
        integration_arn: builtins.str,
    ) -> None:
        '''A reference to a InstanceIntegration resource.

        :param connect_instance_id: The ConnectInstanceId of the InstanceIntegration resource.
        :param integration_arn: The IntegrationArn of the InstanceIntegration resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_connectcampaignsv2 as interfaces_connectcampaignsv2
            
            instance_integration_reference = interfaces_connectcampaignsv2.InstanceIntegrationReference(
                connect_instance_id="connectInstanceId",
                integration_arn="integrationArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__96e9857f7f02b092b8f0e44d7e6264f7137f88b365175351bbea687d9811f4ea)
            check_type(argname="argument connect_instance_id", value=connect_instance_id, expected_type=type_hints["connect_instance_id"])
            check_type(argname="argument integration_arn", value=integration_arn, expected_type=type_hints["integration_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "connect_instance_id": connect_instance_id,
            "integration_arn": integration_arn,
        }

    @builtins.property
    def connect_instance_id(self) -> builtins.str:
        '''The ConnectInstanceId of the InstanceIntegration resource.'''
        result = self._values.get("connect_instance_id")
        assert result is not None, "Required property 'connect_instance_id' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def integration_arn(self) -> builtins.str:
        '''The IntegrationArn of the InstanceIntegration resource.'''
        result = self._values.get("integration_arn")
        assert result is not None, "Required property 'integration_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "InstanceIntegrationReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_connectcampaignsv2.InstanceOnboardingReference",
    jsii_struct_bases=[],
    name_mapping={"connect_instance_id": "connectInstanceId"},
)
class InstanceOnboardingReference:
    def __init__(self, *, connect_instance_id: builtins.str) -> None:
        '''A reference to a InstanceOnboarding resource.

        :param connect_instance_id: The ConnectInstanceId of the InstanceOnboarding resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_connectcampaignsv2 as interfaces_connectcampaignsv2
            
            instance_onboarding_reference = interfaces_connectcampaignsv2.InstanceOnboardingReference(
                connect_instance_id="connectInstanceId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__cee6e3f2a2d119bb104029a3d4b261a967143d964d5a76d6a313bdd7bf18ca01)
            check_type(argname="argument connect_instance_id", value=connect_instance_id, expected_type=type_hints["connect_instance_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "connect_instance_id": connect_instance_id,
        }

    @builtins.property
    def connect_instance_id(self) -> builtins.str:
        '''The ConnectInstanceId of the InstanceOnboarding resource.'''
        result = self._values.get("connect_instance_id")
        assert result is not None, "Required property 'connect_instance_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "InstanceOnboardingReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


__all__ = [
    "CampaignReference",
    "ICampaignRef",
    "IInstanceIntegrationRef",
    "IInstanceOnboardingRef",
    "InstanceIntegrationReference",
    "InstanceOnboardingReference",
]

publication.publish()

def _typecheckingstub__0ab3d91f30808caea4776c079a6a9d4259e089b70e2a75aae311567b18a2d861(
    *,
    campaign_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__96e9857f7f02b092b8f0e44d7e6264f7137f88b365175351bbea687d9811f4ea(
    *,
    connect_instance_id: builtins.str,
    integration_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__cee6e3f2a2d119bb104029a3d4b261a967143d964d5a76d6a313bdd7bf18ca01(
    *,
    connect_instance_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

for cls in [ICampaignRef, IInstanceIntegrationRef, IInstanceOnboardingRef]:
    typing.cast(typing.Any, cls).__protocol_attrs__ = typing.cast(typing.Any, cls).__protocol_attrs__ - set(['__jsii_proxy_class__', '__jsii_type__'])
