r'''
# AWS::DSQL Construct Library

<!--BEGIN STABILITY BANNER-->---


![cfn-resources: Stable](https://img.shields.io/badge/cfn--resources-stable-success.svg?style=for-the-badge)

> All classes with the `Cfn` prefix in this module ([CFN Resources](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_lib)) are always stable and safe to use.

---
<!--END STABILITY BANNER-->

This module is part of the [AWS Cloud Development Kit](https://github.com/aws/aws-cdk) project.

```python
import aws_cdk.aws_dsql as dsql
```

<!--BEGIN CFNONLY DISCLAIMER-->

There are no official hand-written ([L2](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_lib)) constructs for this service yet. Here are some suggestions on how to proceed:

* Search [Construct Hub for DSQL construct libraries](https://constructs.dev/search?q=dsql)
* Use the automatically generated [L1](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_l1_using) constructs, in the same way you would use [the CloudFormation AWS::DSQL resources](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/AWS_DSQL.html) directly.

<!--BEGIN CFNONLY DISCLAIMER-->

There are no hand-written ([L2](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_lib)) constructs for this service yet.
However, you can still use the automatically generated [L1](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_l1_using) constructs, and use this service exactly as you would using CloudFormation directly.

For more information on the resources and properties available for this service, see the [CloudFormation documentation for AWS::DSQL](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/AWS_DSQL.html).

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
    import aws_cdk.interfaces.aws_dsql as _aws_dsql_b9b26312
    import constructs as _constructs_77d1e7e8
else:

    _aws_cdk_0cae9daa = _LazyImport("aws_cdk")
    _aws_dsql_b9b26312 = _LazyImport("aws_cdk.interfaces.aws_dsql")
    _constructs_77d1e7e8 = _LazyImport("constructs")


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_dsql_b9b26312.IClusterRef, _aws_cdk_0cae9daa.ITaggableV2)
class CfnCluster(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_dsql.CfnCluster",
):
    '''The ``AWS::DSQL::Cluster`` resource specifies an cluster. You can use this resource to create, modify, and manage clusters.

    This resource supports both single-Region clusters and multi-Region clusters through the ``MultiRegionProperties`` parameter.
    .. epigraph::

       Creating multi-Region clusters requires additional IAM permissions beyond those needed for single-Region clusters. > - The witness Region specified in ``multiRegionProperties.witnessRegion`` cannot be the same as the cluster's Region.

    *Required permissions*

    - **dsql:CreateCluster** - Required to create a cluster.

    Resources: ``arn:aws:dsql:region:account-id:cluster/*``

    - **dsql:TagResource** - Permission to add tags to a resource.

    Resources: ``arn:aws:dsql:region:account-id:cluster/*``

    - **dsql:PutMultiRegionProperties** - Permission to configure multi-Region properties for a cluster.

    Resources: ``arn:aws:dsql:region:account-id:cluster/*``

    - **dsql:AddPeerCluster** - When specifying ``multiRegionProperties.clusters`` , permission to add peer clusters.

    Resources:

    - Local cluster: ``arn:aws:dsql:region:account-id:cluster/*``
    - Each peer cluster: exact ARN of each specified peer cluster
    - **dsql:PutWitnessRegion** - When specifying ``multiRegionProperties.witnessRegion`` , permission to set a witness Region. This permission is checked both in the cluster Region and in the witness Region.

    Resources: ``arn:aws:dsql:region:account-id:cluster/*``

    Condition Keys: ``dsql:WitnessRegion`` (matching the specified witness region)

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-dsql-cluster.html
    :cloudformationResource: AWS::DSQL::Cluster
    :exampleMetadata: fixture=_generated

    Example::

        from aws_cdk import CfnTag
        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_dsql as dsql
        
        cfn_cluster = dsql.CfnCluster(self, "MyCfnCluster",
            deletion_protection_enabled=False,
            kms_encryption_key="kmsEncryptionKey",
            metric_groups=[dsql.CfnCluster.MetricGroupProperty(
                metric_group="metricGroup"
            )],
            multi_region_properties=dsql.CfnCluster.MultiRegionPropertiesProperty(
                clusters=["clusters"],
                witness_region="witnessRegion"
            ),
            policy_document="policyDocument",
            recovery_period_in_days=123,
            source=dsql.CfnCluster.SourceProperty(
                point_in_time=dsql.CfnCluster.PointInTimeSourceProperty(
                    source_cluster_identifier="sourceClusterIdentifier",
                    target=dsql.CfnCluster.PointInTimeTargetProperty(
                        timespec=dsql.CfnCluster.TimespecProperty(
                            seconds=123,
        
                            # the properties below are optional
                            nanoseconds=123
                        ),
                        timestamp="timestamp"
                    )
                )
            ),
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
        deletion_protection_enabled: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]] = None,
        kms_encryption_key: typing.Optional[builtins.str] = None,
        metric_groups: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCluster.MetricGroupProperty", typing.Dict[builtins.str, typing.Any]]]]]] = None,
        multi_region_properties: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCluster.MultiRegionPropertiesProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        policy_document: typing.Optional[builtins.str] = None,
        recovery_period_in_days: typing.Optional[jsii.Number] = None,
        source: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCluster.SourceProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Create a new ``AWS::DSQL::Cluster``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param deletion_protection_enabled: Whether deletion protection is enabled on this cluster.
        :param kms_encryption_key: The KMS key that encrypts data on the cluster.
        :param metric_groups: The Advanced monitoring metric groups to enable on the cluster. Omit to enable none.
        :param multi_region_properties: Defines the structure for multi-Region cluster configurations, containing the witness Region and peered cluster settings.
        :param policy_document: A resource-based policy document in JSON format. Length constraints: Minimum length of 1. Maximum length of 20480 characters (approximately 20KB).
        :param recovery_period_in_days: The number of days the cluster can be recovered back to, from 0 to 35. 0 turns point-in-time recovery off. If omitted on create, the service default applies; a cluster created from Source gets 0. Removing the property sets it to 0, which turns point-in-time recovery off.
        :param source: Creates this cluster from another cluster's data. Keep this property in the template for the life of the cluster: changing or removing it replaces the cluster with a new one, and CloudFormation deletes this cluster unless UpdateReplacePolicy is Retain.
        :param tags: A map of key and value pairs this cluster is tagged with.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__b82b76673b1942e60f823768c857e13a61b0491cdd1ca21c1f2a574e980d253e)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnClusterProps(
            deletion_protection_enabled=deletion_protection_enabled,
            kms_encryption_key=kms_encryption_key,
            metric_groups=metric_groups,
            multi_region_properties=multi_region_properties,
            policy_document=policy_document,
            recovery_period_in_days=recovery_period_in_days,
            source=source,
            tags=tags,
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="arnForCluster")
    @builtins.classmethod
    def arn_for_cluster(
        cls,
        resource: "_aws_dsql_b9b26312.IClusterRef",
    ) -> builtins.str:
        '''
        :param resource: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__b7c822ed17267e20b96b1503dafd48003185c02d153d26880746d76dfbd24da0)
            check_type(argname="argument resource", value=resource, expected_type=type_hints["resource"])
        return typing.cast(builtins.str, jsii.sinvoke(cls, "arnForCluster", [resource]))

    @jsii.member(jsii_name="fromIdentifier")
    @builtins.classmethod
    def from_identifier(
        cls,
        scope: "_constructs_77d1e7e8.Construct",
        id: builtins.str,
        identifier: builtins.str,
    ) -> "_aws_dsql_b9b26312.IClusterRef":
        '''Creates a new IClusterRef from a identifier.

        :param scope: -
        :param id: -
        :param identifier: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__bccb1b24da44362c4f4e80968f320da6e8a1b50c7b1913648f91026e37e545ce)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
            check_type(argname="argument identifier", value=identifier, expected_type=type_hints["identifier"])
        return typing.cast("_aws_dsql_b9b26312.IClusterRef", jsii.sinvoke(cls, "fromIdentifier", [scope, id, identifier]))

    @jsii.member(jsii_name="isCfnCluster")
    @builtins.classmethod
    def is_cfn_cluster(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnCluster.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__1c1697560911fe68c4c051ec4b05245095fef4939e57bb73fa1cf77e815dd9c5)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnCluster", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__b05414cc6a0a47d76a5604395b89b41d7f04f08f9b28ec25471d8d9dfd914483)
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
            type_hints = cached_type_hints(_typecheckingstub__89daa5d24060578a1ef99b50292d70f5dc9e43d808d9f1f6ce09b7a3dac27778)
            check_type(argname="argument props", value=props, expected_type=type_hints["props"])
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.invoke(self, "renderProperties", [props]))

    @jsii.python.classproperty
    @jsii.member(jsii_name="CFN_RESOURCE_TYPE_NAME")
    @builtins.classmethod
    def CFN_RESOURCE_TYPE_NAME(cls) -> builtins.str:
        '''The CloudFormation resource type name for this resource class.'''
        return typing.cast(builtins.str, jsii.sget(cls, "CFN_RESOURCE_TYPE_NAME"))

    @builtins.property
    @jsii.member(jsii_name="attrCreationTime")
    def attr_creation_time(self) -> builtins.str:
        '''The timestamp when the cluster was created, in ISO 8601 format.

        :cloudformationAttribute: CreationTime
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrCreationTime"))

    @builtins.property
    @jsii.member(jsii_name="attrEncryptionDetails")
    def attr_encryption_details(self) -> "_aws_cdk_0cae9daa.IResolvable":
        '''The encryption configuration details for the cluster.

        :cloudformationAttribute: EncryptionDetails
        '''
        return typing.cast("_aws_cdk_0cae9daa.IResolvable", jsii.get(self, "attrEncryptionDetails"))

    @builtins.property
    @jsii.member(jsii_name="attrEndpoint")
    def attr_endpoint(self) -> builtins.str:
        '''The connection endpoint for the created cluster.

        :cloudformationAttribute: Endpoint
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrEndpoint"))

    @builtins.property
    @jsii.member(jsii_name="attrIdentifier")
    def attr_identifier(self) -> builtins.str:
        '''The unique identifier assigned to the cluster upon creation.

        :cloudformationAttribute: Identifier
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrIdentifier"))

    @builtins.property
    @jsii.member(jsii_name="attrPolicyVersion")
    def attr_policy_version(self) -> builtins.str:
        '''The version number of the cluster's resource based policy.

        :cloudformationAttribute: PolicyVersion
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrPolicyVersion"))

    @builtins.property
    @jsii.member(jsii_name="attrResourceArn")
    def attr_resource_arn(self) -> builtins.str:
        '''The Amazon Resource Name (ARN) of the cluster.

        Used for IAM permissions and resource identification.

        :cloudformationAttribute: ResourceArn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrResourceArn"))

    @builtins.property
    @jsii.member(jsii_name="attrStatus")
    def attr_status(self) -> builtins.str:
        '''The current status of the cluster. Possible values include: CREATING, ACTIVE, DELETING, FAILED.

        The cluster can have two additional status values when working with multi-Region clusters:

        ``PENDING_SETUP`` —Indicates the cluster is being configured

        ``PENDING_DELETE`` —Indicates the cluster is being deleted

        *Note:* These status values only appear for multi-Region cluster operations.

        :cloudformationAttribute: Status
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrStatus"))

    @builtins.property
    @jsii.member(jsii_name="attrVpcEndpoint")
    def attr_vpc_endpoint(self) -> builtins.str:
        '''The DSQL cluster VPC endpoint.

        :cloudformationAttribute: VpcEndpoint
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrVpcEndpoint"))

    @builtins.property
    @jsii.member(jsii_name="attrVpcEndpointServiceName")
    def attr_vpc_endpoint_service_name(self) -> builtins.str:
        '''The VPC Endpoint Service name for the cluster.

        This can be used to create a VPC endpoint to connect to the cluster from within a VPC.

        :cloudformationAttribute: VpcEndpointServiceName
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrVpcEndpointServiceName"))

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
    @jsii.member(jsii_name="clusterRef")
    def cluster_ref(self) -> "_aws_dsql_b9b26312.ClusterReference":
        '''A reference to a Cluster resource.'''
        return typing.cast("_aws_dsql_b9b26312.ClusterReference", jsii.get(self, "clusterRef"))

    @builtins.property
    @jsii.member(jsii_name="deletionProtectionEnabled")
    def deletion_protection_enabled(
        self,
    ) -> typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]]:
        '''Whether deletion protection is enabled on this cluster.'''
        return typing.cast(typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]], jsii.get(self, "deletionProtectionEnabled"))

    @deletion_protection_enabled.setter
    def deletion_protection_enabled(
        self,
        value: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__393f500a888707295be5db6ececab65a69f1c1889e02c7043d1d8ad0ec5e7636)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "deletionProtectionEnabled", value)

    @builtins.property
    @jsii.member(jsii_name="kmsEncryptionKey")
    def kms_encryption_key(self) -> typing.Optional[builtins.str]:
        '''The KMS key that encrypts data on the cluster.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "kmsEncryptionKey"))

    @kms_encryption_key.setter
    def kms_encryption_key(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__8ae716ffcdd031c28de520d863a21a8cc04056fe6c3c1a6e658dd02ea3bae8eb)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "kmsEncryptionKey", value)

    @builtins.property
    @jsii.member(jsii_name="metricGroups")
    def metric_groups(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCluster.MetricGroupProperty"]]]]:
        '''The Advanced monitoring metric groups to enable on the cluster.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCluster.MetricGroupProperty"]]]], jsii.get(self, "metricGroups"))

    @metric_groups.setter
    def metric_groups(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCluster.MetricGroupProperty"]]]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__189538f08ea75721ba8a20a2b36117cf807f0e9146dca45ecf9a0b64b0a45080)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "metricGroups", value)

    @builtins.property
    @jsii.member(jsii_name="multiRegionProperties")
    def multi_region_properties(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCluster.MultiRegionPropertiesProperty"]]:
        '''Defines the structure for multi-Region cluster configurations, containing the witness Region and peered cluster settings.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCluster.MultiRegionPropertiesProperty"]], jsii.get(self, "multiRegionProperties"))

    @multi_region_properties.setter
    def multi_region_properties(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCluster.MultiRegionPropertiesProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__d1cd42de6387e3057eda85830c6674c4cac74a5be160e21869cc4c1b3274381c)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "multiRegionProperties", value)

    @builtins.property
    @jsii.member(jsii_name="policyDocument")
    def policy_document(self) -> typing.Optional[builtins.str]:
        '''A resource-based policy document in JSON format.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "policyDocument"))

    @policy_document.setter
    def policy_document(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__6f00800ace49cc096f415d0c69454c275a5355d0dc03ea8f3bb1677520fc184f)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "policyDocument", value)

    @builtins.property
    @jsii.member(jsii_name="recoveryPeriodInDays")
    def recovery_period_in_days(self) -> typing.Optional[jsii.Number]:
        '''The number of days the cluster can be recovered back to, from 0 to 35.'''
        return typing.cast(typing.Optional[jsii.Number], jsii.get(self, "recoveryPeriodInDays"))

    @recovery_period_in_days.setter
    def recovery_period_in_days(self, value: typing.Optional[jsii.Number]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__9f623e0d5bf60617bd429334b358fa5ac165ea26f951da55cc97a61101427cb2)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "recoveryPeriodInDays", value)

    @builtins.property
    @jsii.member(jsii_name="source")
    def source(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCluster.SourceProperty"]]:
        '''Creates this cluster from another cluster's data.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCluster.SourceProperty"]], jsii.get(self, "source"))

    @source.setter
    def source(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCluster.SourceProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__3039b578c61910cdc47c98be76eace7b3d5d34a778c21d3b36cc8ca672b938dc)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "source", value)

    @builtins.property
    @jsii.member(jsii_name="tags")
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''A map of key and value pairs this cluster is tagged with.'''
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], jsii.get(self, "tags"))

    @tags.setter
    def tags(
        self,
        value: typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__c9eb2f89b2e4104fba43d8d14808715e2f3435951317df69258fecf9b606d598)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tags", value)

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_dsql.CfnCluster.EncryptionDetailsProperty",
        jsii_struct_bases=[],
        name_mapping={
            "encryption_status": "encryptionStatus",
            "encryption_type": "encryptionType",
            "kms_key_arn": "kmsKeyArn",
        },
    )
    class EncryptionDetailsProperty:
        def __init__(
            self,
            *,
            encryption_status: typing.Optional[builtins.str] = None,
            encryption_type: typing.Optional[builtins.str] = None,
            kms_key_arn: typing.Optional[builtins.str] = None,
        ) -> None:
            '''Configuration details about encryption for the cluster including the AWS  key ARN, encryption type, and encryption status.

            :param encryption_status: The status of encryption for the cluster.
            :param encryption_type: The type of encryption that protects the data on your cluster.
            :param kms_key_arn: The ARN of the AWS key that encrypts data in the cluster.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-dsql-cluster-encryptiondetails.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_dsql as dsql
                
                encryption_details_property = dsql.CfnCluster.EncryptionDetailsProperty(
                    encryption_status="encryptionStatus",
                    encryption_type="encryptionType",
                    kms_key_arn="kmsKeyArn"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__dd4156a8f1ca33d4dc585a1af5623fff8b945e08734aa29b92ad1fc93a6bccd0)
                check_type(argname="argument encryption_status", value=encryption_status, expected_type=type_hints["encryption_status"])
                check_type(argname="argument encryption_type", value=encryption_type, expected_type=type_hints["encryption_type"])
                check_type(argname="argument kms_key_arn", value=kms_key_arn, expected_type=type_hints["kms_key_arn"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if encryption_status is not None:
                self._values["encryption_status"] = encryption_status
            if encryption_type is not None:
                self._values["encryption_type"] = encryption_type
            if kms_key_arn is not None:
                self._values["kms_key_arn"] = kms_key_arn

        @builtins.property
        def encryption_status(self) -> typing.Optional[builtins.str]:
            '''The status of encryption for the cluster.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-dsql-cluster-encryptiondetails.html#cfn-dsql-cluster-encryptiondetails-encryptionstatus
            '''
            result = self._values.get("encryption_status")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def encryption_type(self) -> typing.Optional[builtins.str]:
            '''The type of encryption that protects the data on your cluster.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-dsql-cluster-encryptiondetails.html#cfn-dsql-cluster-encryptiondetails-encryptiontype
            '''
            result = self._values.get("encryption_type")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def kms_key_arn(self) -> typing.Optional[builtins.str]:
            '''The ARN of the AWS  key that encrypts data in the cluster.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-dsql-cluster-encryptiondetails.html#cfn-dsql-cluster-encryptiondetails-kmskeyarn
            '''
            result = self._values.get("kms_key_arn")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "EncryptionDetailsProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_dsql.CfnCluster.MetricGroupProperty",
        jsii_struct_bases=[],
        name_mapping={"metric_group": "metricGroup"},
    )
    class MetricGroupProperty:
        def __init__(self, *, metric_group: builtins.str) -> None:
            '''An Advanced monitoring metric group.

            :param metric_group: The name of the metric group. Valid values: STATEMENT_STATISTICS.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-dsql-cluster-metricgroup.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_dsql as dsql
                
                metric_group_property = dsql.CfnCluster.MetricGroupProperty(
                    metric_group="metricGroup"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__2f0bd0a6e333eb9eee72c092a3b69c0d9121194c79d613a07aef77da7a517161)
                check_type(argname="argument metric_group", value=metric_group, expected_type=type_hints["metric_group"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "metric_group": metric_group,
            }

        @builtins.property
        def metric_group(self) -> builtins.str:
            '''The name of the metric group.

            Valid values: STATEMENT_STATISTICS.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-dsql-cluster-metricgroup.html#cfn-dsql-cluster-metricgroup-metricgroup
            '''
            result = self._values.get("metric_group")
            assert result is not None, "Required property 'metric_group' is missing"
            return typing.cast(builtins.str, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "MetricGroupProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_dsql.CfnCluster.MultiRegionPropertiesProperty",
        jsii_struct_bases=[],
        name_mapping={"clusters": "clusters", "witness_region": "witnessRegion"},
    )
    class MultiRegionPropertiesProperty:
        def __init__(
            self,
            *,
            clusters: typing.Optional[typing.Sequence[builtins.str]] = None,
            witness_region: typing.Optional[builtins.str] = None,
        ) -> None:
            '''Defines the structure for multi-Region cluster configurations, containing the witness Region and peered cluster settings.

            :param clusters: The set of peered clusters that form the multi-Region cluster configuration. Each peered cluster represents a database instance in a different Region.
            :param witness_region: The Region that serves as the witness Region for a multi-Region cluster. The witness Region helps maintain cluster consistency and quorum.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-dsql-cluster-multiregionproperties.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_dsql as dsql
                
                multi_region_properties_property = dsql.CfnCluster.MultiRegionPropertiesProperty(
                    clusters=["clusters"],
                    witness_region="witnessRegion"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__b9a11b947e8fa036630c80e949e1619ff609036ee5de58658c8157988d8c212f)
                check_type(argname="argument clusters", value=clusters, expected_type=type_hints["clusters"])
                check_type(argname="argument witness_region", value=witness_region, expected_type=type_hints["witness_region"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if clusters is not None:
                self._values["clusters"] = clusters
            if witness_region is not None:
                self._values["witness_region"] = witness_region

        @builtins.property
        def clusters(self) -> typing.Optional[typing.List[builtins.str]]:
            '''The set of peered clusters that form the multi-Region cluster configuration.

            Each peered cluster represents a database instance in a different Region.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-dsql-cluster-multiregionproperties.html#cfn-dsql-cluster-multiregionproperties-clusters
            '''
            result = self._values.get("clusters")
            return typing.cast(typing.Optional[typing.List[builtins.str]], result)

        @builtins.property
        def witness_region(self) -> typing.Optional[builtins.str]:
            '''The Region that serves as the witness Region for a multi-Region cluster.

            The witness Region helps maintain cluster consistency and quorum.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-dsql-cluster-multiregionproperties.html#cfn-dsql-cluster-multiregionproperties-witnessregion
            '''
            result = self._values.get("witness_region")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "MultiRegionPropertiesProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_dsql.CfnCluster.PointInTimeSourceProperty",
        jsii_struct_bases=[],
        name_mapping={
            "source_cluster_identifier": "sourceClusterIdentifier",
            "target": "target",
        },
    )
    class PointInTimeSourceProperty:
        def __init__(
            self,
            *,
            source_cluster_identifier: builtins.str,
            target: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCluster.PointInTimeTargetProperty", typing.Dict[builtins.str, typing.Any]]],
        ) -> None:
            '''Restores the cluster from a source cluster's data at a point in time.

            :param source_cluster_identifier: The ID or ARN of the source cluster, in the same account and Region. A deleted cluster that is still inside its recovery window can be a source.
            :param target: The point in the source cluster's history to restore. Specify exactly one of Timestamp or Timespec.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-dsql-cluster-pointintimesource.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_dsql as dsql
                
                point_in_time_source_property = dsql.CfnCluster.PointInTimeSourceProperty(
                    source_cluster_identifier="sourceClusterIdentifier",
                    target=dsql.CfnCluster.PointInTimeTargetProperty(
                        timespec=dsql.CfnCluster.TimespecProperty(
                            seconds=123,
                
                            # the properties below are optional
                            nanoseconds=123
                        ),
                        timestamp="timestamp"
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__135acbc6fa6cc8be4d3c32ab0661917272b816766b1539ac134bc875917eba14)
                check_type(argname="argument source_cluster_identifier", value=source_cluster_identifier, expected_type=type_hints["source_cluster_identifier"])
                check_type(argname="argument target", value=target, expected_type=type_hints["target"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "source_cluster_identifier": source_cluster_identifier,
                "target": target,
            }

        @builtins.property
        def source_cluster_identifier(self) -> builtins.str:
            '''The ID or ARN of the source cluster, in the same account and Region.

            A deleted cluster that is still inside its recovery window can be a source.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-dsql-cluster-pointintimesource.html#cfn-dsql-cluster-pointintimesource-sourceclusteridentifier
            '''
            result = self._values.get("source_cluster_identifier")
            assert result is not None, "Required property 'source_cluster_identifier' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def target(
            self,
        ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCluster.PointInTimeTargetProperty"]:
            '''The point in the source cluster's history to restore.

            Specify exactly one of Timestamp or Timespec.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-dsql-cluster-pointintimesource.html#cfn-dsql-cluster-pointintimesource-target
            '''
            result = self._values.get("target")
            assert result is not None, "Required property 'target' is missing"
            return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCluster.PointInTimeTargetProperty"], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "PointInTimeSourceProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_dsql.CfnCluster.PointInTimeTargetProperty",
        jsii_struct_bases=[],
        name_mapping={"timespec": "timespec", "timestamp": "timestamp"},
    )
    class PointInTimeTargetProperty:
        def __init__(
            self,
            *,
            timespec: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCluster.TimespecProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            timestamp: typing.Optional[builtins.str] = None,
        ) -> None:
            '''The point in the source cluster's history to restore.

            Specify exactly one of Timestamp or Timespec.

            :param timespec: An instant as seconds and nanoseconds since 1970-01-01T00:00:00Z.
            :param timestamp: An instant in RFC 3339 format, for example 2026-06-13T18:30:00Z. Fractional seconds are kept to the millisecond.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-dsql-cluster-pointintimetarget.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_dsql as dsql
                
                point_in_time_target_property = dsql.CfnCluster.PointInTimeTargetProperty(
                    timespec=dsql.CfnCluster.TimespecProperty(
                        seconds=123,
                
                        # the properties below are optional
                        nanoseconds=123
                    ),
                    timestamp="timestamp"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__3dfb4f3684f03b5fd6c95717314769f23028521d1b26b13833699d5384e29446)
                check_type(argname="argument timespec", value=timespec, expected_type=type_hints["timespec"])
                check_type(argname="argument timestamp", value=timestamp, expected_type=type_hints["timestamp"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if timespec is not None:
                self._values["timespec"] = timespec
            if timestamp is not None:
                self._values["timestamp"] = timestamp

        @builtins.property
        def timespec(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCluster.TimespecProperty"]]:
            '''An instant as seconds and nanoseconds since 1970-01-01T00:00:00Z.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-dsql-cluster-pointintimetarget.html#cfn-dsql-cluster-pointintimetarget-timespec
            '''
            result = self._values.get("timespec")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCluster.TimespecProperty"]], result)

        @builtins.property
        def timestamp(self) -> typing.Optional[builtins.str]:
            '''An instant in RFC 3339 format, for example 2026-06-13T18:30:00Z.

            Fractional seconds are kept to the millisecond.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-dsql-cluster-pointintimetarget.html#cfn-dsql-cluster-pointintimetarget-timestamp
            '''
            result = self._values.get("timestamp")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "PointInTimeTargetProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_dsql.CfnCluster.SourceProperty",
        jsii_struct_bases=[],
        name_mapping={"point_in_time": "pointInTime"},
    )
    class SourceProperty:
        def __init__(
            self,
            *,
            point_in_time: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCluster.PointInTimeSourceProperty", typing.Dict[builtins.str, typing.Any]]],
        ) -> None:
            '''Creates this cluster from another cluster's data.

            Keep this property in the template for the life of the cluster: changing or removing it replaces the cluster with a new one, and CloudFormation deletes this cluster unless UpdateReplacePolicy is Retain.

            :param point_in_time: Restores the cluster from a source cluster's data at a point in time.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-dsql-cluster-source.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_dsql as dsql
                
                source_property = dsql.CfnCluster.SourceProperty(
                    point_in_time=dsql.CfnCluster.PointInTimeSourceProperty(
                        source_cluster_identifier="sourceClusterIdentifier",
                        target=dsql.CfnCluster.PointInTimeTargetProperty(
                            timespec=dsql.CfnCluster.TimespecProperty(
                                seconds=123,
                
                                # the properties below are optional
                                nanoseconds=123
                            ),
                            timestamp="timestamp"
                        )
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__e9313c40298012ce0187d5a7d50d218a76d28a0efd42e2a096bcf409da4d6858)
                check_type(argname="argument point_in_time", value=point_in_time, expected_type=type_hints["point_in_time"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "point_in_time": point_in_time,
            }

        @builtins.property
        def point_in_time(
            self,
        ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCluster.PointInTimeSourceProperty"]:
            '''Restores the cluster from a source cluster's data at a point in time.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-dsql-cluster-source.html#cfn-dsql-cluster-source-pointintime
            '''
            result = self._values.get("point_in_time")
            assert result is not None, "Required property 'point_in_time' is missing"
            return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCluster.PointInTimeSourceProperty"], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "SourceProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_dsql.CfnCluster.TimespecProperty",
        jsii_struct_bases=[],
        name_mapping={"seconds": "seconds", "nanoseconds": "nanoseconds"},
    )
    class TimespecProperty:
        def __init__(
            self,
            *,
            seconds: jsii.Number,
            nanoseconds: typing.Optional[jsii.Number] = None,
        ) -> None:
            '''An instant as seconds and nanoseconds since 1970-01-01T00:00:00Z.

            :param seconds: Whole seconds since 1970-01-01T00:00:00Z.
            :param nanoseconds: Nanoseconds added to Seconds, from 0 to 999999999. Defaults to 0.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-dsql-cluster-timespec.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_dsql as dsql
                
                timespec_property = dsql.CfnCluster.TimespecProperty(
                    seconds=123,
                
                    # the properties below are optional
                    nanoseconds=123
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__ef9879acb46c04395c2622d739efb82d6df1867f71d970a5c7eba3524214cff3)
                check_type(argname="argument seconds", value=seconds, expected_type=type_hints["seconds"])
                check_type(argname="argument nanoseconds", value=nanoseconds, expected_type=type_hints["nanoseconds"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "seconds": seconds,
            }
            if nanoseconds is not None:
                self._values["nanoseconds"] = nanoseconds

        @builtins.property
        def seconds(self) -> jsii.Number:
            '''Whole seconds since 1970-01-01T00:00:00Z.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-dsql-cluster-timespec.html#cfn-dsql-cluster-timespec-seconds
            '''
            result = self._values.get("seconds")
            assert result is not None, "Required property 'seconds' is missing"
            return typing.cast(jsii.Number, result)

        @builtins.property
        def nanoseconds(self) -> typing.Optional[jsii.Number]:
            '''Nanoseconds added to Seconds, from 0 to 999999999.

            Defaults to 0.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-dsql-cluster-timespec.html#cfn-dsql-cluster-timespec-nanoseconds
            '''
            result = self._values.get("nanoseconds")
            return typing.cast(typing.Optional[jsii.Number], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "TimespecProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_dsql.CfnClusterProps",
    jsii_struct_bases=[],
    name_mapping={
        "deletion_protection_enabled": "deletionProtectionEnabled",
        "kms_encryption_key": "kmsEncryptionKey",
        "metric_groups": "metricGroups",
        "multi_region_properties": "multiRegionProperties",
        "policy_document": "policyDocument",
        "recovery_period_in_days": "recoveryPeriodInDays",
        "source": "source",
        "tags": "tags",
    },
)
class CfnClusterProps:
    def __init__(
        self,
        *,
        deletion_protection_enabled: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]] = None,
        kms_encryption_key: typing.Optional[builtins.str] = None,
        metric_groups: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCluster.MetricGroupProperty", typing.Dict[builtins.str, typing.Any]]]]]] = None,
        multi_region_properties: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCluster.MultiRegionPropertiesProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        policy_document: typing.Optional[builtins.str] = None,
        recovery_period_in_days: typing.Optional[jsii.Number] = None,
        source: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCluster.SourceProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Properties for defining a ``CfnCluster``.

        :param deletion_protection_enabled: Whether deletion protection is enabled on this cluster.
        :param kms_encryption_key: The KMS key that encrypts data on the cluster.
        :param metric_groups: The Advanced monitoring metric groups to enable on the cluster. Omit to enable none.
        :param multi_region_properties: Defines the structure for multi-Region cluster configurations, containing the witness Region and peered cluster settings.
        :param policy_document: A resource-based policy document in JSON format. Length constraints: Minimum length of 1. Maximum length of 20480 characters (approximately 20KB).
        :param recovery_period_in_days: The number of days the cluster can be recovered back to, from 0 to 35. 0 turns point-in-time recovery off. If omitted on create, the service default applies; a cluster created from Source gets 0. Removing the property sets it to 0, which turns point-in-time recovery off.
        :param source: Creates this cluster from another cluster's data. Keep this property in the template for the life of the cluster: changing or removing it replaces the cluster with a new one, and CloudFormation deletes this cluster unless UpdateReplacePolicy is Retain.
        :param tags: A map of key and value pairs this cluster is tagged with.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-dsql-cluster.html
        :exampleMetadata: fixture=_generated

        Example::

            from aws_cdk import CfnTag
            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_dsql as dsql
            
            cfn_cluster_props = dsql.CfnClusterProps(
                deletion_protection_enabled=False,
                kms_encryption_key="kmsEncryptionKey",
                metric_groups=[dsql.CfnCluster.MetricGroupProperty(
                    metric_group="metricGroup"
                )],
                multi_region_properties=dsql.CfnCluster.MultiRegionPropertiesProperty(
                    clusters=["clusters"],
                    witness_region="witnessRegion"
                ),
                policy_document="policyDocument",
                recovery_period_in_days=123,
                source=dsql.CfnCluster.SourceProperty(
                    point_in_time=dsql.CfnCluster.PointInTimeSourceProperty(
                        source_cluster_identifier="sourceClusterIdentifier",
                        target=dsql.CfnCluster.PointInTimeTargetProperty(
                            timespec=dsql.CfnCluster.TimespecProperty(
                                seconds=123,
            
                                # the properties below are optional
                                nanoseconds=123
                            ),
                            timestamp="timestamp"
                        )
                    )
                ),
                tags=[CfnTag(
                    key="key",
                    value="value"
                )]
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__c99b78beafe41f2e25cbcc0b8a8aff58ff66a77464bef06dbf9128ff75ebd08c)
            check_type(argname="argument deletion_protection_enabled", value=deletion_protection_enabled, expected_type=type_hints["deletion_protection_enabled"])
            check_type(argname="argument kms_encryption_key", value=kms_encryption_key, expected_type=type_hints["kms_encryption_key"])
            check_type(argname="argument metric_groups", value=metric_groups, expected_type=type_hints["metric_groups"])
            check_type(argname="argument multi_region_properties", value=multi_region_properties, expected_type=type_hints["multi_region_properties"])
            check_type(argname="argument policy_document", value=policy_document, expected_type=type_hints["policy_document"])
            check_type(argname="argument recovery_period_in_days", value=recovery_period_in_days, expected_type=type_hints["recovery_period_in_days"])
            check_type(argname="argument source", value=source, expected_type=type_hints["source"])
            check_type(argname="argument tags", value=tags, expected_type=type_hints["tags"])
        self._values: typing.Dict[builtins.str, typing.Any] = {}
        if deletion_protection_enabled is not None:
            self._values["deletion_protection_enabled"] = deletion_protection_enabled
        if kms_encryption_key is not None:
            self._values["kms_encryption_key"] = kms_encryption_key
        if metric_groups is not None:
            self._values["metric_groups"] = metric_groups
        if multi_region_properties is not None:
            self._values["multi_region_properties"] = multi_region_properties
        if policy_document is not None:
            self._values["policy_document"] = policy_document
        if recovery_period_in_days is not None:
            self._values["recovery_period_in_days"] = recovery_period_in_days
        if source is not None:
            self._values["source"] = source
        if tags is not None:
            self._values["tags"] = tags

    @builtins.property
    def deletion_protection_enabled(
        self,
    ) -> typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]]:
        '''Whether deletion protection is enabled on this cluster.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-dsql-cluster.html#cfn-dsql-cluster-deletionprotectionenabled
        '''
        result = self._values.get("deletion_protection_enabled")
        return typing.cast(typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]], result)

    @builtins.property
    def kms_encryption_key(self) -> typing.Optional[builtins.str]:
        '''The KMS key that encrypts data on the cluster.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-dsql-cluster.html#cfn-dsql-cluster-kmsencryptionkey
        '''
        result = self._values.get("kms_encryption_key")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def metric_groups(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCluster.MetricGroupProperty"]]]]:
        '''The Advanced monitoring metric groups to enable on the cluster.

        Omit to enable none.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-dsql-cluster.html#cfn-dsql-cluster-metricgroups
        '''
        result = self._values.get("metric_groups")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCluster.MetricGroupProperty"]]]], result)

    @builtins.property
    def multi_region_properties(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCluster.MultiRegionPropertiesProperty"]]:
        '''Defines the structure for multi-Region cluster configurations, containing the witness Region and peered cluster settings.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-dsql-cluster.html#cfn-dsql-cluster-multiregionproperties
        '''
        result = self._values.get("multi_region_properties")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCluster.MultiRegionPropertiesProperty"]], result)

    @builtins.property
    def policy_document(self) -> typing.Optional[builtins.str]:
        '''A resource-based policy document in JSON format.

        Length constraints: Minimum length of 1. Maximum length of 20480 characters (approximately 20KB).

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-dsql-cluster.html#cfn-dsql-cluster-policydocument
        '''
        result = self._values.get("policy_document")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def recovery_period_in_days(self) -> typing.Optional[jsii.Number]:
        '''The number of days the cluster can be recovered back to, from 0 to 35.

        0 turns point-in-time recovery off. If omitted on create, the service default applies; a cluster created from Source gets 0. Removing the property sets it to 0, which turns point-in-time recovery off.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-dsql-cluster.html#cfn-dsql-cluster-recoveryperiodindays
        '''
        result = self._values.get("recovery_period_in_days")
        return typing.cast(typing.Optional[jsii.Number], result)

    @builtins.property
    def source(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCluster.SourceProperty"]]:
        '''Creates this cluster from another cluster's data.

        Keep this property in the template for the life of the cluster: changing or removing it replaces the cluster with a new one, and CloudFormation deletes this cluster unless UpdateReplacePolicy is Retain.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-dsql-cluster.html#cfn-dsql-cluster-source
        '''
        result = self._values.get("source")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCluster.SourceProperty"]], result)

    @builtins.property
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''A map of key and value pairs this cluster is tagged with.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-dsql-cluster.html#cfn-dsql-cluster-tags
        '''
        result = self._values.get("tags")
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnClusterProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_dsql_b9b26312.IStreamRef, _aws_cdk_0cae9daa.ITaggableV2)
class CfnStream(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_dsql.CfnStream",
):
    '''Resource Type definition for AWS::DSQL::Stream.

    A change data capture (CDC) stream for an Amazon Aurora DSQL cluster, delivering database changes to a target destination such as Amazon Kinesis Data Streams.

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-dsql-stream.html
    :cloudformationResource: AWS::DSQL::Stream
    :exampleMetadata: fixture=_generated

    Example::

        from aws_cdk import CfnTag
        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_dsql as dsql
        
        cfn_stream = dsql.CfnStream(self, "MyCfnStream",
            cluster_identifier="clusterIdentifier",
            format="format",
            ordering="ordering",
            target_definition=dsql.CfnStream.TargetDefinitionProperty(
                kinesis=dsql.CfnStream.KinesisTargetDefinitionProperty(
                    role_arn="roleArn",
                    stream_arn="streamArn"
                )
            ),
        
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
        cluster_identifier: builtins.str,
        format: builtins.str,
        ordering: builtins.str,
        target_definition: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnStream.TargetDefinitionProperty", typing.Dict[builtins.str, typing.Any]]],
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Create a new ``AWS::DSQL::Stream``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param cluster_identifier: The ID of the cluster for which to create the stream.
        :param format: The format of the stream records.
        :param ordering: The ordering mode for the stream. Determines how change events are ordered when delivered to the target.
        :param target_definition: The target destination configuration for the stream. Contains Kinesis stream configuration including stream ARN and IAM role ARN.
        :param tags: An array of key-value pairs to apply to this stream.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__44e42a1f909c24c7952aa70e43acee8fea0d09104c84aea887e7431b33f3b43d)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnStreamProps(
            cluster_identifier=cluster_identifier,
            format=format,
            ordering=ordering,
            target_definition=target_definition,
            tags=tags,
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="arnForStream")
    @builtins.classmethod
    def arn_for_stream(cls, resource: "_aws_dsql_b9b26312.IStreamRef") -> builtins.str:
        '''
        :param resource: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__097e6d99b46aaf513e851c9a0bd5c1a269533249589d7e92862e8545a009f17e)
            check_type(argname="argument resource", value=resource, expected_type=type_hints["resource"])
        return typing.cast(builtins.str, jsii.sinvoke(cls, "arnForStream", [resource]))

    @jsii.member(jsii_name="isCfnStream")
    @builtins.classmethod
    def is_cfn_stream(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnStream.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__29ae699adee607c333118a46dc6679ee97bc5b1995b6df4c48185058ff053721)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnStream", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__3d26a2b00f280a0ad7be2b071a575861c086c2aab5c9d209cb1f2d45307b7cb6)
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
            type_hints = cached_type_hints(_typecheckingstub__1f05c16e5db416d3da3b67ded9de2e4c6766cf3814f63185264967c82f8f6180)
            check_type(argname="argument props", value=props, expected_type=type_hints["props"])
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.invoke(self, "renderProperties", [props]))

    @jsii.python.classproperty
    @jsii.member(jsii_name="CFN_RESOURCE_TYPE_NAME")
    @builtins.classmethod
    def CFN_RESOURCE_TYPE_NAME(cls) -> builtins.str:
        '''The CloudFormation resource type name for this resource class.'''
        return typing.cast(builtins.str, jsii.sget(cls, "CFN_RESOURCE_TYPE_NAME"))

    @builtins.property
    @jsii.member(jsii_name="attrArn")
    def attr_arn(self) -> builtins.str:
        '''The Amazon Resource Name (ARN) of the stream.

        :cloudformationAttribute: Arn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrArn"))

    @builtins.property
    @jsii.member(jsii_name="attrCreationTime")
    def attr_creation_time(self) -> builtins.str:
        '''The timestamp when the stream was created.

        :cloudformationAttribute: CreationTime
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrCreationTime"))

    @builtins.property
    @jsii.member(jsii_name="attrStatus")
    def attr_status(self) -> builtins.str:
        '''The current status of the stream.

        :cloudformationAttribute: Status
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrStatus"))

    @builtins.property
    @jsii.member(jsii_name="attrStreamIdentifier")
    def attr_stream_identifier(self) -> builtins.str:
        '''The ID of the stream.

        :cloudformationAttribute: StreamIdentifier
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrStreamIdentifier"))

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
    @jsii.member(jsii_name="streamRef")
    def stream_ref(self) -> "_aws_dsql_b9b26312.StreamReference":
        '''A reference to a Stream resource.'''
        return typing.cast("_aws_dsql_b9b26312.StreamReference", jsii.get(self, "streamRef"))

    @builtins.property
    @jsii.member(jsii_name="clusterIdentifier")
    def cluster_identifier(self) -> builtins.str:
        '''The ID of the cluster for which to create the stream.'''
        return typing.cast(builtins.str, jsii.get(self, "clusterIdentifier"))

    @cluster_identifier.setter
    def cluster_identifier(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__2bcdf121ec770e40ea4118985c7f540772ae177e20044cd0531adf24c4503f41)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "clusterIdentifier", value)

    @builtins.property
    @jsii.member(jsii_name="format")
    def format(self) -> builtins.str:
        '''The format of the stream records.'''
        return typing.cast(builtins.str, jsii.get(self, "format"))

    @format.setter
    def format(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__e111a88cf213e060a2d2a55e697b93c9163b8b087ed2b68adb6a75dd3af349f2)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "format", value)

    @builtins.property
    @jsii.member(jsii_name="ordering")
    def ordering(self) -> builtins.str:
        '''The ordering mode for the stream.'''
        return typing.cast(builtins.str, jsii.get(self, "ordering"))

    @ordering.setter
    def ordering(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__3337da9e6b49a87034ac2bb8ee32c92d830a6393d99c5718d5f7795c0c708cb8)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "ordering", value)

    @builtins.property
    @jsii.member(jsii_name="targetDefinition")
    def target_definition(
        self,
    ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnStream.TargetDefinitionProperty"]:
        '''The target destination configuration for the stream.'''
        return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnStream.TargetDefinitionProperty"], jsii.get(self, "targetDefinition"))

    @target_definition.setter
    def target_definition(
        self,
        value: typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnStream.TargetDefinitionProperty"],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__afc34a6c139013c31d6eda42fa4b959f8fe80b61fb367b96568179cec0db6b61)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "targetDefinition", value)

    @builtins.property
    @jsii.member(jsii_name="tags")
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''An array of key-value pairs to apply to this stream.'''
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], jsii.get(self, "tags"))

    @tags.setter
    def tags(
        self,
        value: typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__3e9b1b13e97f04be54e1c0ac26cdda803dd5df3d2c37e44822478c09fdf06d47)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tags", value)

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_dsql.CfnStream.KinesisTargetDefinitionProperty",
        jsii_struct_bases=[],
        name_mapping={"role_arn": "roleArn", "stream_arn": "streamArn"},
    )
    class KinesisTargetDefinitionProperty:
        def __init__(self, *, role_arn: builtins.str, stream_arn: builtins.str) -> None:
            '''Kinesis stream target configuration.

            :param role_arn: The ARN of the IAM role that grants permission to write to the Kinesis stream. This can be a standard role (arn:aws:iam::account-id:role/role-name) or a role with a path prefix (arn:aws:iam::account-id:role/service-role/role-name), such as roles auto-created by the console.
            :param stream_arn: The ARN of the Kinesis stream.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-dsql-stream-kinesistargetdefinition.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_dsql as dsql
                
                kinesis_target_definition_property = dsql.CfnStream.KinesisTargetDefinitionProperty(
                    role_arn="roleArn",
                    stream_arn="streamArn"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__d12b26c47114b5a3382839d18521e0feed2bcb074fb797302ace6535dc486d7f)
                check_type(argname="argument role_arn", value=role_arn, expected_type=type_hints["role_arn"])
                check_type(argname="argument stream_arn", value=stream_arn, expected_type=type_hints["stream_arn"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "role_arn": role_arn,
                "stream_arn": stream_arn,
            }

        @builtins.property
        def role_arn(self) -> builtins.str:
            '''The ARN of the IAM role that grants permission to write to the Kinesis stream.

            This can be a standard role (arn:aws:iam::account-id:role/role-name) or a role with a path prefix (arn:aws:iam::account-id:role/service-role/role-name), such as roles auto-created by the console.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-dsql-stream-kinesistargetdefinition.html#cfn-dsql-stream-kinesistargetdefinition-rolearn
            '''
            result = self._values.get("role_arn")
            assert result is not None, "Required property 'role_arn' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def stream_arn(self) -> builtins.str:
            '''The ARN of the Kinesis stream.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-dsql-stream-kinesistargetdefinition.html#cfn-dsql-stream-kinesistargetdefinition-streamarn
            '''
            result = self._values.get("stream_arn")
            assert result is not None, "Required property 'stream_arn' is missing"
            return typing.cast(builtins.str, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "KinesisTargetDefinitionProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_dsql.CfnStream.TargetDefinitionProperty",
        jsii_struct_bases=[],
        name_mapping={"kinesis": "kinesis"},
    )
    class TargetDefinitionProperty:
        def __init__(
            self,
            *,
            kinesis: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnStream.KinesisTargetDefinitionProperty", typing.Dict[builtins.str, typing.Any]]],
        ) -> None:
            '''The target destination configuration for the stream.

            Contains Kinesis stream configuration including stream ARN and IAM role ARN.

            :param kinesis: Kinesis stream target configuration.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-dsql-stream-targetdefinition.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_dsql as dsql
                
                target_definition_property = dsql.CfnStream.TargetDefinitionProperty(
                    kinesis=dsql.CfnStream.KinesisTargetDefinitionProperty(
                        role_arn="roleArn",
                        stream_arn="streamArn"
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__3e944b8e655d0c4631a6c81165959019fd5b35667d1ee83a7adf7bcbe8ba50c1)
                check_type(argname="argument kinesis", value=kinesis, expected_type=type_hints["kinesis"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "kinesis": kinesis,
            }

        @builtins.property
        def kinesis(
            self,
        ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnStream.KinesisTargetDefinitionProperty"]:
            '''Kinesis stream target configuration.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-dsql-stream-targetdefinition.html#cfn-dsql-stream-targetdefinition-kinesis
            '''
            result = self._values.get("kinesis")
            assert result is not None, "Required property 'kinesis' is missing"
            return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnStream.KinesisTargetDefinitionProperty"], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "TargetDefinitionProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_dsql.CfnStreamProps",
    jsii_struct_bases=[],
    name_mapping={
        "cluster_identifier": "clusterIdentifier",
        "format": "format",
        "ordering": "ordering",
        "target_definition": "targetDefinition",
        "tags": "tags",
    },
)
class CfnStreamProps:
    def __init__(
        self,
        *,
        cluster_identifier: builtins.str,
        format: builtins.str,
        ordering: builtins.str,
        target_definition: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnStream.TargetDefinitionProperty", typing.Dict[builtins.str, typing.Any]]],
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Properties for defining a ``CfnStream``.

        :param cluster_identifier: The ID of the cluster for which to create the stream.
        :param format: The format of the stream records.
        :param ordering: The ordering mode for the stream. Determines how change events are ordered when delivered to the target.
        :param target_definition: The target destination configuration for the stream. Contains Kinesis stream configuration including stream ARN and IAM role ARN.
        :param tags: An array of key-value pairs to apply to this stream.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-dsql-stream.html
        :exampleMetadata: fixture=_generated

        Example::

            from aws_cdk import CfnTag
            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_dsql as dsql
            
            cfn_stream_props = dsql.CfnStreamProps(
                cluster_identifier="clusterIdentifier",
                format="format",
                ordering="ordering",
                target_definition=dsql.CfnStream.TargetDefinitionProperty(
                    kinesis=dsql.CfnStream.KinesisTargetDefinitionProperty(
                        role_arn="roleArn",
                        stream_arn="streamArn"
                    )
                ),
            
                # the properties below are optional
                tags=[CfnTag(
                    key="key",
                    value="value"
                )]
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__d1a8f43e1af3b0eb26d9278f6bca94af06e8324bd88dbba56f2383326ddb7c29)
            check_type(argname="argument cluster_identifier", value=cluster_identifier, expected_type=type_hints["cluster_identifier"])
            check_type(argname="argument format", value=format, expected_type=type_hints["format"])
            check_type(argname="argument ordering", value=ordering, expected_type=type_hints["ordering"])
            check_type(argname="argument target_definition", value=target_definition, expected_type=type_hints["target_definition"])
            check_type(argname="argument tags", value=tags, expected_type=type_hints["tags"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "cluster_identifier": cluster_identifier,
            "format": format,
            "ordering": ordering,
            "target_definition": target_definition,
        }
        if tags is not None:
            self._values["tags"] = tags

    @builtins.property
    def cluster_identifier(self) -> builtins.str:
        '''The ID of the cluster for which to create the stream.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-dsql-stream.html#cfn-dsql-stream-clusteridentifier
        '''
        result = self._values.get("cluster_identifier")
        assert result is not None, "Required property 'cluster_identifier' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def format(self) -> builtins.str:
        '''The format of the stream records.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-dsql-stream.html#cfn-dsql-stream-format
        '''
        result = self._values.get("format")
        assert result is not None, "Required property 'format' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def ordering(self) -> builtins.str:
        '''The ordering mode for the stream.

        Determines how change events are ordered when delivered to the target.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-dsql-stream.html#cfn-dsql-stream-ordering
        '''
        result = self._values.get("ordering")
        assert result is not None, "Required property 'ordering' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def target_definition(
        self,
    ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnStream.TargetDefinitionProperty"]:
        '''The target destination configuration for the stream.

        Contains Kinesis stream configuration including stream ARN and IAM role ARN.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-dsql-stream.html#cfn-dsql-stream-targetdefinition
        '''
        result = self._values.get("target_definition")
        assert result is not None, "Required property 'target_definition' is missing"
        return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnStream.TargetDefinitionProperty"], result)

    @builtins.property
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''An array of key-value pairs to apply to this stream.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-dsql-stream.html#cfn-dsql-stream-tags
        '''
        result = self._values.get("tags")
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnStreamProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


__all__ = [
    "CfnCluster",
    "CfnClusterProps",
    "CfnStream",
    "CfnStreamProps",
]

publication.publish()

def _typecheckingstub__b82b76673b1942e60f823768c857e13a61b0491cdd1ca21c1f2a574e980d253e(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    deletion_protection_enabled: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]] = None,
    kms_encryption_key: typing.Optional[builtins.str] = None,
    metric_groups: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCluster.MetricGroupProperty, typing.Dict[builtins.str, typing.Any]]]]]] = None,
    multi_region_properties: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCluster.MultiRegionPropertiesProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    policy_document: typing.Optional[builtins.str] = None,
    recovery_period_in_days: typing.Optional[jsii.Number] = None,
    source: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCluster.SourceProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__b7c822ed17267e20b96b1503dafd48003185c02d153d26880746d76dfbd24da0(
    resource: _aws_dsql_b9b26312.IClusterRef,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__bccb1b24da44362c4f4e80968f320da6e8a1b50c7b1913648f91026e37e545ce(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    identifier: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__1c1697560911fe68c4c051ec4b05245095fef4939e57bb73fa1cf77e815dd9c5(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__b05414cc6a0a47d76a5604395b89b41d7f04f08f9b28ec25471d8d9dfd914483(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__89daa5d24060578a1ef99b50292d70f5dc9e43d808d9f1f6ce09b7a3dac27778(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__393f500a888707295be5db6ececab65a69f1c1889e02c7043d1d8ad0ec5e7636(
    value: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__8ae716ffcdd031c28de520d863a21a8cc04056fe6c3c1a6e658dd02ea3bae8eb(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__189538f08ea75721ba8a20a2b36117cf807f0e9146dca45ecf9a0b64b0a45080(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.List[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnCluster.MetricGroupProperty]]]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__d1cd42de6387e3057eda85830c6674c4cac74a5be160e21869cc4c1b3274381c(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnCluster.MultiRegionPropertiesProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__6f00800ace49cc096f415d0c69454c275a5355d0dc03ea8f3bb1677520fc184f(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__9f623e0d5bf60617bd429334b358fa5ac165ea26f951da55cc97a61101427cb2(
    value: typing.Optional[jsii.Number],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3039b578c61910cdc47c98be76eace7b3d5d34a778c21d3b36cc8ca672b938dc(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnCluster.SourceProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__c9eb2f89b2e4104fba43d8d14808715e2f3435951317df69258fecf9b606d598(
    value: typing.Optional[typing.List[_aws_cdk_0cae9daa.CfnTag]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__dd4156a8f1ca33d4dc585a1af5623fff8b945e08734aa29b92ad1fc93a6bccd0(
    *,
    encryption_status: typing.Optional[builtins.str] = None,
    encryption_type: typing.Optional[builtins.str] = None,
    kms_key_arn: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__2f0bd0a6e333eb9eee72c092a3b69c0d9121194c79d613a07aef77da7a517161(
    *,
    metric_group: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__b9a11b947e8fa036630c80e949e1619ff609036ee5de58658c8157988d8c212f(
    *,
    clusters: typing.Optional[typing.Sequence[builtins.str]] = None,
    witness_region: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__135acbc6fa6cc8be4d3c32ab0661917272b816766b1539ac134bc875917eba14(
    *,
    source_cluster_identifier: builtins.str,
    target: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCluster.PointInTimeTargetProperty, typing.Dict[builtins.str, typing.Any]]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3dfb4f3684f03b5fd6c95717314769f23028521d1b26b13833699d5384e29446(
    *,
    timespec: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCluster.TimespecProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    timestamp: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e9313c40298012ce0187d5a7d50d218a76d28a0efd42e2a096bcf409da4d6858(
    *,
    point_in_time: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCluster.PointInTimeSourceProperty, typing.Dict[builtins.str, typing.Any]]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__ef9879acb46c04395c2622d739efb82d6df1867f71d970a5c7eba3524214cff3(
    *,
    seconds: jsii.Number,
    nanoseconds: typing.Optional[jsii.Number] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__c99b78beafe41f2e25cbcc0b8a8aff58ff66a77464bef06dbf9128ff75ebd08c(
    *,
    deletion_protection_enabled: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]] = None,
    kms_encryption_key: typing.Optional[builtins.str] = None,
    metric_groups: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCluster.MetricGroupProperty, typing.Dict[builtins.str, typing.Any]]]]]] = None,
    multi_region_properties: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCluster.MultiRegionPropertiesProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    policy_document: typing.Optional[builtins.str] = None,
    recovery_period_in_days: typing.Optional[jsii.Number] = None,
    source: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCluster.SourceProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__44e42a1f909c24c7952aa70e43acee8fea0d09104c84aea887e7431b33f3b43d(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    cluster_identifier: builtins.str,
    format: builtins.str,
    ordering: builtins.str,
    target_definition: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnStream.TargetDefinitionProperty, typing.Dict[builtins.str, typing.Any]]],
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__097e6d99b46aaf513e851c9a0bd5c1a269533249589d7e92862e8545a009f17e(
    resource: _aws_dsql_b9b26312.IStreamRef,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__29ae699adee607c333118a46dc6679ee97bc5b1995b6df4c48185058ff053721(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3d26a2b00f280a0ad7be2b071a575861c086c2aab5c9d209cb1f2d45307b7cb6(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__1f05c16e5db416d3da3b67ded9de2e4c6766cf3814f63185264967c82f8f6180(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__2bcdf121ec770e40ea4118985c7f540772ae177e20044cd0531adf24c4503f41(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e111a88cf213e060a2d2a55e697b93c9163b8b087ed2b68adb6a75dd3af349f2(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3337da9e6b49a87034ac2bb8ee32c92d830a6393d99c5718d5f7795c0c708cb8(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__afc34a6c139013c31d6eda42fa4b959f8fe80b61fb367b96568179cec0db6b61(
    value: typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnStream.TargetDefinitionProperty],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3e9b1b13e97f04be54e1c0ac26cdda803dd5df3d2c37e44822478c09fdf06d47(
    value: typing.Optional[typing.List[_aws_cdk_0cae9daa.CfnTag]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__d12b26c47114b5a3382839d18521e0feed2bcb074fb797302ace6535dc486d7f(
    *,
    role_arn: builtins.str,
    stream_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3e944b8e655d0c4631a6c81165959019fd5b35667d1ee83a7adf7bcbe8ba50c1(
    *,
    kinesis: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnStream.KinesisTargetDefinitionProperty, typing.Dict[builtins.str, typing.Any]]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__d1a8f43e1af3b0eb26d9278f6bca94af06e8324bd88dbba56f2383326ddb7c29(
    *,
    cluster_identifier: builtins.str,
    format: builtins.str,
    ordering: builtins.str,
    target_definition: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnStream.TargetDefinitionProperty, typing.Dict[builtins.str, typing.Any]]],
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass
