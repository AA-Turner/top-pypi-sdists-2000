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
    jsii_type="aws-cdk-lib.interfaces.aws_backupexternal.ApplianceNodeReference",
    jsii_struct_bases=[],
    name_mapping={"appliance_arn": "applianceArn", "node_arn": "nodeArn"},
)
class ApplianceNodeReference:
    def __init__(self, *, appliance_arn: builtins.str, node_arn: builtins.str) -> None:
        '''A reference to a ApplianceNode resource.

        :param appliance_arn: The ApplianceArn of the ApplianceNode resource.
        :param node_arn: The NodeArn of the ApplianceNode resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_backupexternal as interfaces_backupexternal
            
            appliance_node_reference = interfaces_backupexternal.ApplianceNodeReference(
                appliance_arn="applianceArn",
                node_arn="nodeArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__c99c8f68761f8d9cdf94520ab17220d536fbef19d68ddd9431f0a88d538385a9)
            check_type(argname="argument appliance_arn", value=appliance_arn, expected_type=type_hints["appliance_arn"])
            check_type(argname="argument node_arn", value=node_arn, expected_type=type_hints["node_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "appliance_arn": appliance_arn,
            "node_arn": node_arn,
        }

    @builtins.property
    def appliance_arn(self) -> builtins.str:
        '''The ApplianceArn of the ApplianceNode resource.'''
        result = self._values.get("appliance_arn")
        assert result is not None, "Required property 'appliance_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def node_arn(self) -> builtins.str:
        '''The NodeArn of the ApplianceNode resource.'''
        result = self._values.get("node_arn")
        assert result is not None, "Required property 'node_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ApplianceNodeReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_backupexternal.ApplianceReference",
    jsii_struct_bases=[],
    name_mapping={"appliance_arn": "applianceArn"},
)
class ApplianceReference:
    def __init__(self, *, appliance_arn: builtins.str) -> None:
        '''A reference to a Appliance resource.

        :param appliance_arn: The ApplianceArn of the Appliance resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_backupexternal as interfaces_backupexternal
            
            appliance_reference = interfaces_backupexternal.ApplianceReference(
                appliance_arn="applianceArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__eb805346dc7dbe3c511c4298392e2a2184bea90e48984c8160e14a0f192a8bfe)
            check_type(argname="argument appliance_arn", value=appliance_arn, expected_type=type_hints["appliance_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "appliance_arn": appliance_arn,
        }

    @builtins.property
    def appliance_arn(self) -> builtins.str:
        '''The ApplianceArn of the Appliance resource.'''
        result = self._values.get("appliance_arn")
        assert result is not None, "Required property 'appliance_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ApplianceReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_backupexternal.IApplianceNodeRef"
)
class IApplianceNodeRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ApplianceNode.'''

    @builtins.property
    @jsii.member(jsii_name="applianceNodeRef")
    def appliance_node_ref(self) -> "ApplianceNodeReference":
        '''A reference to a ApplianceNode resource.'''
        ...


class _IApplianceNodeRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ApplianceNode.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_backupexternal.IApplianceNodeRef"

    @builtins.property
    @jsii.member(jsii_name="applianceNodeRef")
    def appliance_node_ref(self) -> "ApplianceNodeReference":
        '''A reference to a ApplianceNode resource.'''
        return typing.cast("ApplianceNodeReference", jsii.get(self, "applianceNodeRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IApplianceNodeRef).__jsii_proxy_class__ = lambda : _IApplianceNodeRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_backupexternal.IApplianceRef")
class IApplianceRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Appliance.'''

    @builtins.property
    @jsii.member(jsii_name="applianceRef")
    def appliance_ref(self) -> "ApplianceReference":
        '''A reference to a Appliance resource.'''
        ...


class _IApplianceRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Appliance.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_backupexternal.IApplianceRef"

    @builtins.property
    @jsii.member(jsii_name="applianceRef")
    def appliance_ref(self) -> "ApplianceReference":
        '''A reference to a Appliance resource.'''
        return typing.cast("ApplianceReference", jsii.get(self, "applianceRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IApplianceRef).__jsii_proxy_class__ = lambda : _IApplianceRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_backupexternal.IResourceProviderRef"
)
class IResourceProviderRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ResourceProvider.'''

    @builtins.property
    @jsii.member(jsii_name="resourceProviderRef")
    def resource_provider_ref(self) -> "ResourceProviderReference":
        '''A reference to a ResourceProvider resource.'''
        ...


class _IResourceProviderRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ResourceProvider.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_backupexternal.IResourceProviderRef"

    @builtins.property
    @jsii.member(jsii_name="resourceProviderRef")
    def resource_provider_ref(self) -> "ResourceProviderReference":
        '''A reference to a ResourceProvider resource.'''
        return typing.cast("ResourceProviderReference", jsii.get(self, "resourceProviderRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IResourceProviderRef).__jsii_proxy_class__ = lambda : _IResourceProviderRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_backupexternal.IResourceTargetRef"
)
class IResourceTargetRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ResourceTarget.'''

    @builtins.property
    @jsii.member(jsii_name="resourceTargetRef")
    def resource_target_ref(self) -> "ResourceTargetReference":
        '''A reference to a ResourceTarget resource.'''
        ...


class _IResourceTargetRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ResourceTarget.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_backupexternal.IResourceTargetRef"

    @builtins.property
    @jsii.member(jsii_name="resourceTargetRef")
    def resource_target_ref(self) -> "ResourceTargetReference":
        '''A reference to a ResourceTarget resource.'''
        return typing.cast("ResourceTargetReference", jsii.get(self, "resourceTargetRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IResourceTargetRef).__jsii_proxy_class__ = lambda : _IResourceTargetRefProxy


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_backupexternal.ResourceProviderReference",
    jsii_struct_bases=[],
    name_mapping={"resource_provider_arn": "resourceProviderArn"},
)
class ResourceProviderReference:
    def __init__(self, *, resource_provider_arn: builtins.str) -> None:
        '''A reference to a ResourceProvider resource.

        :param resource_provider_arn: The Arn of the ResourceProvider resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_backupexternal as interfaces_backupexternal
            
            resource_provider_reference = interfaces_backupexternal.ResourceProviderReference(
                resource_provider_arn="resourceProviderArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__f47ae3937f9d3215cf4348fca92cd65f5ac3426e1579d742ebb3b5a8b09b8b23)
            check_type(argname="argument resource_provider_arn", value=resource_provider_arn, expected_type=type_hints["resource_provider_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "resource_provider_arn": resource_provider_arn,
        }

    @builtins.property
    def resource_provider_arn(self) -> builtins.str:
        '''The Arn of the ResourceProvider resource.'''
        result = self._values.get("resource_provider_arn")
        assert result is not None, "Required property 'resource_provider_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ResourceProviderReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_backupexternal.ResourceTargetReference",
    jsii_struct_bases=[],
    name_mapping={"resource_target_arn": "resourceTargetArn"},
)
class ResourceTargetReference:
    def __init__(self, *, resource_target_arn: builtins.str) -> None:
        '''A reference to a ResourceTarget resource.

        :param resource_target_arn: The Arn of the ResourceTarget resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_backupexternal as interfaces_backupexternal
            
            resource_target_reference = interfaces_backupexternal.ResourceTargetReference(
                resource_target_arn="resourceTargetArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__6fd0136c59293efd9348690e49d3332d048d89e21af0d62ddbd0ea6d8359fa29)
            check_type(argname="argument resource_target_arn", value=resource_target_arn, expected_type=type_hints["resource_target_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "resource_target_arn": resource_target_arn,
        }

    @builtins.property
    def resource_target_arn(self) -> builtins.str:
        '''The Arn of the ResourceTarget resource.'''
        result = self._values.get("resource_target_arn")
        assert result is not None, "Required property 'resource_target_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ResourceTargetReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


__all__ = [
    "ApplianceNodeReference",
    "ApplianceReference",
    "IApplianceNodeRef",
    "IApplianceRef",
    "IResourceProviderRef",
    "IResourceTargetRef",
    "ResourceProviderReference",
    "ResourceTargetReference",
]

publication.publish()

def _typecheckingstub__c99c8f68761f8d9cdf94520ab17220d536fbef19d68ddd9431f0a88d538385a9(
    *,
    appliance_arn: builtins.str,
    node_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__eb805346dc7dbe3c511c4298392e2a2184bea90e48984c8160e14a0f192a8bfe(
    *,
    appliance_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f47ae3937f9d3215cf4348fca92cd65f5ac3426e1579d742ebb3b5a8b09b8b23(
    *,
    resource_provider_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__6fd0136c59293efd9348690e49d3332d048d89e21af0d62ddbd0ea6d8359fa29(
    *,
    resource_target_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

for cls in [IApplianceNodeRef, IApplianceRef, IResourceProviderRef, IResourceTargetRef]:
    typing.cast(typing.Any, cls).__protocol_attrs__ = typing.cast(typing.Any, cls).__protocol_attrs__ - set(['__jsii_proxy_class__', '__jsii_type__'])
