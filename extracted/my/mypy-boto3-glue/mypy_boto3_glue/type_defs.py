"""
Type annotations for glue service type definitions.

[Documentation](https://youtype.github.io/boto3_stubs_docs/mypy_boto3_glue/type_defs/)

Copyright 2026 Vlad Emelianov

Usage::

    ```python
    from mypy_boto3_glue.type_defs import NotificationPropertyTypeDef

    data: NotificationPropertyTypeDef = ...
    ```
"""

from __future__ import annotations

import sys
from collections.abc import Mapping, Sequence
from datetime import datetime
from typing import IO, Any, Union

from botocore.response import StreamingBody

from .literals import (
    AdditionalOptionKeysType,
    AggFunctionType,
    AllowFullTableExternalDataAccessEnumType,
    AuthenticationTypeType,
    AutoUpgradeStatusType,
    BackfillErrorCodeType,
    BlueprintRunStateType,
    BlueprintStatusType,
    CatalogDiscoveryModeType,
    CatalogEncryptionModeType,
    CloudWatchEncryptionModeType,
    ColumnStatisticsStateType,
    ColumnStatisticsTypeType,
    CompactionStrategyType,
    ComparatorType,
    CompatibilityType,
    CompressionTypeType,
    ComputationTypeType,
    ComputeEnvironmentType,
    ConfigurationSourceType,
    ConnectionPropertyKeyType,
    ConnectionStatusType,
    ConnectionTypeType,
    ConnectorOAuth2GrantTypeType,
    ContentTypeType,
    CrawlerHistoryStateType,
    CrawlerLineageSettingsType,
    CrawlerProvisioningStatusType,
    CrawlerStateType,
    CrawlStateType,
    CsvHeaderOptionType,
    CsvSerdeOptionType,
    DatabaseAttributesType,
    DataFormatType,
    DataOperationType,
    DataQualityEncryptionModeType,
    DataQualityEngineType,
    DataQualityEvaluationConfigLevelType,
    DataQualityEvaluationConfigManagedRulesetType,
    DataQualityEvaluationConfigTriggerType,
    DataQualityEvaluationRunModeType,
    DataQualityModelStatusType,
    DataQualityRuleResultStatusType,
    DdbExportTypeType,
    DeleteBehaviorType,
    DeltaTargetCompressionTypeType,
    DQCompositeRuleEvaluationMethodType,
    DQStopJobOnFailureTimingType,
    DQTransformOutputType,
    EnableHybridValuesType,
    ExecutionClassType,
    ExecutionStatusType,
    ExistConditionType,
    ExportSettingType,
    ExportStatusType,
    FieldDataTypeType,
    FieldFilterOperatorType,
    FieldNameType,
    FilterLogicalOperatorType,
    FilterModeType,
    FilterOperationType,
    FilterOperatorType,
    FilterValueTypeType,
    FunctionTypeType,
    GlueRecordTypeType,
    GlueResourceTypeType,
    GovernanceModeType,
    HTTPMethodType,
    HudiTargetCompressionTypeType,
    IcebergNullOrderType,
    IcebergSortDirectionType,
    IcebergTargetCompressionTypeType,
    IcebergUpdateActionType,
    InclusionAnnotationValueType,
    IntegrationStatusType,
    JDBCConnectionTypeType,
    JDBCDataTypeType,
    JdbcMetadataEntryType,
    JobBookmarksEncryptionModeType,
    JobModeType,
    JobRunStateType,
    JoinTypeType,
    LanguageType,
    LastCrawlStatusType,
    LastRefreshTypeType,
    LogicalType,
    MaterializedViewRefreshStateType,
    MaterializedViewRefreshTypeType,
    MLUserDataEncryptionModeStringType,
    NodeTypeType,
    OAuth2GrantTypeType,
    ObservationConfigurationType,
    ObservationModeType,
    OverwriteChildResourcePermissionsWithDefaultEnumType,
    ParamTypeType,
    ParquetCompressionTypeType,
    PartitionIndexStatusType,
    PermissionType,
    PermissionTypeType,
    PiiTypeType,
    PrincipalTypeType,
    PropertyLocationType,
    PropertyTypeType,
    QuoteCharType,
    RecommendationModeType,
    RecrawlBehaviorType,
    RegistryStatusType,
    ResourceActionType,
    ResourceShareTypeType,
    ResourceStateType,
    ResourceTypeType,
    ResultTypeEnumType,
    S3EncryptionModeType,
    ScheduleStateType,
    ScheduleTypeType,
    SchemaStatusType,
    SchemaVersionStatusType,
    SearchFilterComparatorType,
    SearchSortOrderType,
    SeparatorType,
    SessionStatusType,
    SessionTypeType,
    SettingSourceType,
    SortDirectionTypeType,
    SortType,
    SourceControlAuthStrategyType,
    SourceControlProviderType,
    StartingPositionType,
    StatementStateType,
    StatisticEvaluationLevelType,
    StatusType,
    SubObjectSourceTypeType,
    SyncStatusType,
    TableAttributesType,
    TableOptimizerEventTypeType,
    TableOptimizerTypeType,
    TableResourceShareTypeType,
    TargetFormatType,
    TaskRunSortColumnTypeType,
    TaskStatusTypeType,
    TaskTypeType,
    TransformSortColumnTypeType,
    TransformStatusTypeType,
    TriggerStateType,
    TriggerTypeType,
    UnionTypeType,
    UnnestSpecType,
    UpdateBehaviorType,
    UpdateCatalogBehaviorType,
    UpgradeConsentType,
    ViewDialectType,
    ViewUpdateActionType,
    WorkerTypeType,
    WorkflowRunStatusType,
)

if sys.version_info >= (3, 12):
    from typing import Literal, NotRequired, TypedDict
else:
    from typing_extensions import Literal, NotRequired, TypedDict


__all__ = (
    "ActionOutputTypeDef",
    "ActionTypeDef",
    "ActionUnionTypeDef",
    "AggregateOperationOutputTypeDef",
    "AggregateOperationTypeDef",
    "AggregateOperationUnionTypeDef",
    "AggregateOutputTypeDef",
    "AggregateTypeDef",
    "AggregateUnionTypeDef",
    "AllowedValueTypeDef",
    "AmazonRedshiftAdvancedOptionTypeDef",
    "AmazonRedshiftNodeDataOutputTypeDef",
    "AmazonRedshiftNodeDataTypeDef",
    "AmazonRedshiftNodeDataUnionTypeDef",
    "AmazonRedshiftSourceOutputTypeDef",
    "AmazonRedshiftSourceTypeDef",
    "AmazonRedshiftSourceUnionTypeDef",
    "AmazonRedshiftTargetOutputTypeDef",
    "AmazonRedshiftTargetTypeDef",
    "AmazonRedshiftTargetUnionTypeDef",
    "AnnotationErrorTypeDef",
    "ApplyMappingOutputTypeDef",
    "ApplyMappingPaginatorTypeDef",
    "ApplyMappingTypeDef",
    "ApplyMappingUnionTypeDef",
    "AssetFormEntryTypeDef",
    "AssetFormInputTypeDef",
    "AssetTypeFormOutputTypeDef",
    "AssetTypeItemTypeDef",
    "AssetsExportResultTypeDef",
    "AssetsExportTypeDef",
    "AssetsSyncConfigurationTypeDef",
    "AssociateGlossaryTermsRequestTypeDef",
    "AssociateGlossaryTermsResponseTypeDef",
    "AthenaConnectorSourceOutputTypeDef",
    "AthenaConnectorSourceTypeDef",
    "AthenaConnectorSourceUnionTypeDef",
    "AuditContextTypeDef",
    "AuthConfigurationTypeDef",
    "AuthenticationConfigurationInputTypeDef",
    "AuthenticationConfigurationTypeDef",
    "AuthorizationCodePropertiesTypeDef",
    "AutoDataQualityTypeDef",
    "AutoUpgradeMetadataTypeDef",
    "BackfillErrorTypeDef",
    "BasicAuthenticationCredentialsTypeDef",
    "BasicAuthenticationPropertiesTypeDef",
    "BasicCatalogTargetOutputTypeDef",
    "BasicCatalogTargetTypeDef",
    "BasicCatalogTargetUnionTypeDef",
    "BatchCreatePartitionRequestTypeDef",
    "BatchCreatePartitionResponseTypeDef",
    "BatchDeleteConnectionRequestTypeDef",
    "BatchDeleteConnectionResponseTypeDef",
    "BatchDeletePartitionRequestTypeDef",
    "BatchDeletePartitionResponseTypeDef",
    "BatchDeleteTableRequestTypeDef",
    "BatchDeleteTableResponseTypeDef",
    "BatchDeleteTableVersionRequestTypeDef",
    "BatchDeleteTableVersionResponseTypeDef",
    "BatchGetBlueprintsRequestTypeDef",
    "BatchGetBlueprintsResponseTypeDef",
    "BatchGetCrawlersRequestTypeDef",
    "BatchGetCrawlersResponseTypeDef",
    "BatchGetCustomEntityTypesRequestTypeDef",
    "BatchGetCustomEntityTypesResponseTypeDef",
    "BatchGetDataQualityResultRequestTypeDef",
    "BatchGetDataQualityResultResponseTypeDef",
    "BatchGetDataQualityResultV2RequestTypeDef",
    "BatchGetDataQualityResultV2ResponseTypeDef",
    "BatchGetDataQualityRulesetEvaluationRunRequestTypeDef",
    "BatchGetDataQualityRulesetEvaluationRunResponseTypeDef",
    "BatchGetDevEndpointsRequestTypeDef",
    "BatchGetDevEndpointsResponseTypeDef",
    "BatchGetIterableFormsRequestTypeDef",
    "BatchGetIterableFormsResponseTypeDef",
    "BatchGetJobsRequestTypeDef",
    "BatchGetJobsResponseTypeDef",
    "BatchGetPartitionRequestTypeDef",
    "BatchGetPartitionResponseTypeDef",
    "BatchGetTableOptimizerEntryTypeDef",
    "BatchGetTableOptimizerErrorTypeDef",
    "BatchGetTableOptimizerRequestTypeDef",
    "BatchGetTableOptimizerResponseTypeDef",
    "BatchGetTriggersRequestTypeDef",
    "BatchGetTriggersResponseTypeDef",
    "BatchGetWorkflowsRequestTypeDef",
    "BatchGetWorkflowsResponseTypeDef",
    "BatchPutDataQualityStatisticAnnotationRequestTypeDef",
    "BatchPutDataQualityStatisticAnnotationResponseTypeDef",
    "BatchStopJobRunErrorTypeDef",
    "BatchStopJobRunRequestTypeDef",
    "BatchStopJobRunResponseTypeDef",
    "BatchStopJobRunSuccessfulSubmissionTypeDef",
    "BatchTableOptimizerTypeDef",
    "BatchUpdatePartitionFailureEntryTypeDef",
    "BatchUpdatePartitionRequestEntryTypeDef",
    "BatchUpdatePartitionRequestTypeDef",
    "BatchUpdatePartitionResponseTypeDef",
    "BetweenConfigurationTypeDef",
    "BinaryColumnStatisticsDataTypeDef",
    "BlobTypeDef",
    "BlueprintDetailsTypeDef",
    "BlueprintRunTypeDef",
    "BlueprintTypeDef",
    "BooleanColumnStatisticsDataTypeDef",
    "CancelDataQualityRuleRecommendationRunRequestTypeDef",
    "CancelDataQualityRulesetEvaluationRunRequestTypeDef",
    "CancelMLTaskRunRequestTypeDef",
    "CancelMLTaskRunResponseTypeDef",
    "CancelStatementRequestTypeDef",
    "CapabilitiesTypeDef",
    "CatalogDeltaSourceOutputTypeDef",
    "CatalogDeltaSourceTypeDef",
    "CatalogDeltaSourceUnionTypeDef",
    "CatalogDiscoveryErrorTypeDef",
    "CatalogEntryTypeDef",
    "CatalogHudiSourceOutputTypeDef",
    "CatalogHudiSourceTypeDef",
    "CatalogHudiSourceUnionTypeDef",
    "CatalogIcebergSourceOutputTypeDef",
    "CatalogIcebergSourceTypeDef",
    "CatalogIcebergSourceUnionTypeDef",
    "CatalogImportStatusTypeDef",
    "CatalogInputTypeDef",
    "CatalogKafkaSourceOutputTypeDef",
    "CatalogKafkaSourceTypeDef",
    "CatalogKafkaSourceUnionTypeDef",
    "CatalogKinesisSourceOutputTypeDef",
    "CatalogKinesisSourceTypeDef",
    "CatalogKinesisSourceUnionTypeDef",
    "CatalogPropertiesOutputTypeDef",
    "CatalogPropertiesTypeDef",
    "CatalogSchemaChangePolicyTypeDef",
    "CatalogSourceOutputTypeDef",
    "CatalogSourceTypeDef",
    "CatalogSourceUnionTypeDef",
    "CatalogTableConfigOptionsTypeDef",
    "CatalogTargetOutputTypeDef",
    "CatalogTargetTypeDef",
    "CatalogTypeDef",
    "CheckSchemaVersionValidityInputTypeDef",
    "CheckSchemaVersionValidityResponseTypeDef",
    "ClassifierTypeDef",
    "ClientCredentialsPropertiesTypeDef",
    "CloudWatchEncryptionTypeDef",
    "CodeGenConfigurationNodeOutputTypeDef",
    "CodeGenConfigurationNodePaginatorTypeDef",
    "CodeGenConfigurationNodeTypeDef",
    "CodeGenConfigurationNodeUnionTypeDef",
    "CodeGenEdgeTypeDef",
    "CodeGenNodeArgTypeDef",
    "CodeGenNodeOutputTypeDef",
    "CodeGenNodeTypeDef",
    "CodeGenNodeUnionTypeDef",
    "ColumnErrorTypeDef",
    "ColumnImportanceTypeDef",
    "ColumnOutputTypeDef",
    "ColumnRowFilterTypeDef",
    "ColumnStatisticsDataOutputTypeDef",
    "ColumnStatisticsDataTypeDef",
    "ColumnStatisticsDataUnionTypeDef",
    "ColumnStatisticsErrorTypeDef",
    "ColumnStatisticsOutputTypeDef",
    "ColumnStatisticsTaskRunTypeDef",
    "ColumnStatisticsTaskSettingsTypeDef",
    "ColumnStatisticsTypeDef",
    "ColumnStatisticsUnionTypeDef",
    "ColumnTypeDef",
    "ColumnUnionTypeDef",
    "CompactionConfigurationTypeDef",
    "CompactionMetricsTypeDef",
    "ComputeEnvironmentConfigurationTypeDef",
    "ConditionExpressionTypeDef",
    "ConditionTypeDef",
    "ConfigurationObjectOutputTypeDef",
    "ConfigurationObjectTypeDef",
    "ConfusionMatrixTypeDef",
    "ConnectionInputTypeDef",
    "ConnectionPasswordEncryptionTypeDef",
    "ConnectionPropertiesConfigurationTypeDef",
    "ConnectionTypeBriefTypeDef",
    "ConnectionTypeDef",
    "ConnectionTypeVariantTypeDef",
    "ConnectionsListOutputTypeDef",
    "ConnectionsListTypeDef",
    "ConnectionsListUnionTypeDef",
    "ConnectorAuthenticationConfigurationTypeDef",
    "ConnectorAuthorizationCodePropertiesTypeDef",
    "ConnectorDataSourceOutputTypeDef",
    "ConnectorDataSourceTypeDef",
    "ConnectorDataSourceUnionTypeDef",
    "ConnectorDataTargetOutputTypeDef",
    "ConnectorDataTargetTypeDef",
    "ConnectorDataTargetUnionTypeDef",
    "ConnectorOAuth2PropertiesTypeDef",
    "ConnectorPropertyOutputTypeDef",
    "ConnectorPropertyTypeDef",
    "ConnectorPropertyUnionTypeDef",
    "CrawlTypeDef",
    "CrawlerHistoryTypeDef",
    "CrawlerMetricsTypeDef",
    "CrawlerNodeDetailsTypeDef",
    "CrawlerTargetsOutputTypeDef",
    "CrawlerTargetsTypeDef",
    "CrawlerTargetsUnionTypeDef",
    "CrawlerTypeDef",
    "CrawlsFilterTypeDef",
    "CreateBlueprintRequestTypeDef",
    "CreateBlueprintResponseTypeDef",
    "CreateCatalogRequestTypeDef",
    "CreateClassifierRequestTypeDef",
    "CreateColumnStatisticsTaskSettingsRequestTypeDef",
    "CreateConnectionRequestTypeDef",
    "CreateConnectionResponseTypeDef",
    "CreateCrawlerRequestTypeDef",
    "CreateCsvClassifierRequestTypeDef",
    "CreateCustomEntityTypeRequestTypeDef",
    "CreateCustomEntityTypeResponseTypeDef",
    "CreateDataQualityEvaluationConfigRequestTypeDef",
    "CreateDataQualityEvaluationConfigResponseTypeDef",
    "CreateDataQualityRulesetRequestTypeDef",
    "CreateDataQualityRulesetResponseTypeDef",
    "CreateDatabaseRequestTypeDef",
    "CreateDevEndpointRequestTypeDef",
    "CreateDevEndpointResponseTypeDef",
    "CreateGlossaryRequestTypeDef",
    "CreateGlossaryResponseTypeDef",
    "CreateGlossaryTermRequestTypeDef",
    "CreateGlossaryTermResponseTypeDef",
    "CreateGlueIdentityCenterConfigurationRequestTypeDef",
    "CreateGlueIdentityCenterConfigurationResponseTypeDef",
    "CreateGrokClassifierRequestTypeDef",
    "CreateIcebergTableInputTypeDef",
    "CreateIntegrationRequestTypeDef",
    "CreateIntegrationResourcePropertyRequestTypeDef",
    "CreateIntegrationResourcePropertyResponseTypeDef",
    "CreateIntegrationResponseTypeDef",
    "CreateIntegrationTablePropertiesRequestTypeDef",
    "CreateJobRequestTypeDef",
    "CreateJobResponseTypeDef",
    "CreateJsonClassifierRequestTypeDef",
    "CreateMLTransformRequestTypeDef",
    "CreateMLTransformResponseTypeDef",
    "CreatePartitionIndexRequestTypeDef",
    "CreatePartitionRequestTypeDef",
    "CreateRegistryInputTypeDef",
    "CreateRegistryResponseTypeDef",
    "CreateSchemaInputTypeDef",
    "CreateSchemaResponseTypeDef",
    "CreateScriptRequestTypeDef",
    "CreateScriptResponseTypeDef",
    "CreateSecurityConfigurationRequestTypeDef",
    "CreateSecurityConfigurationResponseTypeDef",
    "CreateSessionRequestTypeDef",
    "CreateSessionResponseTypeDef",
    "CreateTableOptimizerRequestTypeDef",
    "CreateTableRequestTypeDef",
    "CreateTriggerRequestTypeDef",
    "CreateTriggerResponseTypeDef",
    "CreateUsageProfileRequestTypeDef",
    "CreateUsageProfileResponseTypeDef",
    "CreateUserDefinedFunctionRequestTypeDef",
    "CreateWorkflowRequestTypeDef",
    "CreateWorkflowResponseTypeDef",
    "CreateXMLClassifierRequestTypeDef",
    "CredentialBrokerPropertiesOutputTypeDef",
    "CredentialBrokerPropertiesTypeDef",
    "CredentialBrokerPropertiesUnionTypeDef",
    "CsvClassifierTypeDef",
    "CursorConfigurationTypeDef",
    "CustomAuthenticationPropertiesTypeDef",
    "CustomCodeOutputTypeDef",
    "CustomCodeTypeDef",
    "CustomCodeUnionTypeDef",
    "CustomEntityTypeTypeDef",
    "DDBELTCatalogAdditionalOptionsTypeDef",
    "DDBELTConnectionOptionsTypeDef",
    "DQResultsPublishingOptionsTypeDef",
    "DQStopJobOnFailureOptionsTypeDef",
    "DataCatalogEncryptionSettingsTypeDef",
    "DataLakeAccessPropertiesOutputTypeDef",
    "DataLakeAccessPropertiesTypeDef",
    "DataLakePrincipalTypeDef",
    "DataQualityAggregatedMetricsTypeDef",
    "DataQualityAnalyzerResultOutputTypeDef",
    "DataQualityAnalyzerResultTypeDef",
    "DataQualityAnalyzerResultUnionTypeDef",
    "DataQualityConfigurationV2TypeDef",
    "DataQualityEncryptionTypeDef",
    "DataQualityEvaluationConfigAdditionalRunOptionsTypeDef",
    "DataQualityEvaluationConfigDataSourceOutputTypeDef",
    "DataQualityEvaluationConfigDataSourceTypeDef",
    "DataQualityEvaluationConfigDataSourceUnionTypeDef",
    "DataQualityEvaluationConfigGlueTablesOutputTypeDef",
    "DataQualityEvaluationConfigGlueTablesTypeDef",
    "DataQualityEvaluationConfigListDataSourceTypeDef",
    "DataQualityEvaluationConfigListDetailsTypeDef",
    "DataQualityEvaluationConfigListGlueTablesTypeDef",
    "DataQualityEvaluationRunAdditionalRunOptionsTypeDef",
    "DataQualityExportResultTypeDef",
    "DataQualityExportTypeDef",
    "DataQualityGlueTableOutputTypeDef",
    "DataQualityGlueTableTypeDef",
    "DataQualityGlueTableUnionTypeDef",
    "DataQualityMetricValuesTypeDef",
    "DataQualityObservationOutputTypeDef",
    "DataQualityObservationTypeDef",
    "DataQualityObservationUnionTypeDef",
    "DataQualityResultDescriptionTypeDef",
    "DataQualityResultFilterCriteriaTypeDef",
    "DataQualityResultTypeDef",
    "DataQualityResultV2ItemTypeDef",
    "DataQualityResultsV2DescriptionTypeDef",
    "DataQualityResultsV2FilterCriteriaTypeDef",
    "DataQualityRuleRecommendationRunAdditionalRunOptionsTypeDef",
    "DataQualityRuleRecommendationRunDescriptionTypeDef",
    "DataQualityRuleRecommendationRunFilterTypeDef",
    "DataQualityRuleResultOutputTypeDef",
    "DataQualityRuleResultTypeDef",
    "DataQualityRuleResultUnionTypeDef",
    "DataQualityRuleResultsOptionsTypeDef",
    "DataQualityRulesetEvaluationRunDescriptionTypeDef",
    "DataQualityRulesetEvaluationRunFilterTypeDef",
    "DataQualityRulesetEvaluationRunTypeDef",
    "DataQualityRulesetFilterCriteriaTypeDef",
    "DataQualityRulesetListDetailsTypeDef",
    "DataQualityTargetTableTypeDef",
    "DataQualityTelemetryTypeDef",
    "DataSourceOutputTypeDef",
    "DataSourceTypeDef",
    "DataSourceUnionTypeDef",
    "DatabaseIdentifierTypeDef",
    "DatabaseInputTypeDef",
    "DatabaseTypeDef",
    "DatapointInclusionAnnotationTypeDef",
    "DatatypeTypeDef",
    "DateColumnStatisticsDataOutputTypeDef",
    "DateColumnStatisticsDataTypeDef",
    "DateColumnStatisticsDataUnionTypeDef",
    "DecimalColumnStatisticsDataOutputTypeDef",
    "DecimalColumnStatisticsDataTypeDef",
    "DecimalColumnStatisticsDataUnionTypeDef",
    "DecimalNumberOutputTypeDef",
    "DecimalNumberTypeDef",
    "DecimalNumberUnionTypeDef",
    "DeleteAssetRequestTypeDef",
    "DeleteAttachmentRequestTypeDef",
    "DeleteAttachmentResponseTypeDef",
    "DeleteBlueprintRequestTypeDef",
    "DeleteBlueprintResponseTypeDef",
    "DeleteCatalogRequestTypeDef",
    "DeleteClassifierRequestTypeDef",
    "DeleteColumnStatisticsForPartitionRequestTypeDef",
    "DeleteColumnStatisticsForTableRequestTypeDef",
    "DeleteColumnStatisticsTaskSettingsRequestTypeDef",
    "DeleteConnectionRequestTypeDef",
    "DeleteConnectionTypeRequestTypeDef",
    "DeleteCrawlerRequestTypeDef",
    "DeleteCustomEntityTypeRequestTypeDef",
    "DeleteCustomEntityTypeResponseTypeDef",
    "DeleteDataQualityEvaluationConfigRequestTypeDef",
    "DeleteDataQualityRulesetRequestTypeDef",
    "DeleteDatabaseRequestTypeDef",
    "DeleteDevEndpointRequestTypeDef",
    "DeleteFormTypeRequestTypeDef",
    "DeleteGlossaryRequestTypeDef",
    "DeleteGlossaryTermRequestTypeDef",
    "DeleteIntegrationRequestTypeDef",
    "DeleteIntegrationResourcePropertyRequestTypeDef",
    "DeleteIntegrationResponseTypeDef",
    "DeleteIntegrationTablePropertiesRequestTypeDef",
    "DeleteJobRequestTypeDef",
    "DeleteJobResponseTypeDef",
    "DeleteMLTransformRequestTypeDef",
    "DeleteMLTransformResponseTypeDef",
    "DeletePartitionIndexRequestTypeDef",
    "DeletePartitionRequestTypeDef",
    "DeleteRegistryInputTypeDef",
    "DeleteRegistryResponseTypeDef",
    "DeleteResourcePolicyRequestTypeDef",
    "DeleteSchemaInputTypeDef",
    "DeleteSchemaResponseTypeDef",
    "DeleteSchemaVersionsInputTypeDef",
    "DeleteSchemaVersionsResponseTypeDef",
    "DeleteSecurityConfigurationRequestTypeDef",
    "DeleteSessionRequestTypeDef",
    "DeleteSessionResponseTypeDef",
    "DeleteTableOptimizerRequestTypeDef",
    "DeleteTableRequestTypeDef",
    "DeleteTableVersionRequestTypeDef",
    "DeleteTriggerRequestTypeDef",
    "DeleteTriggerResponseTypeDef",
    "DeleteUsageProfileRequestTypeDef",
    "DeleteUserDefinedFunctionRequestTypeDef",
    "DeleteWorkflowRequestTypeDef",
    "DeleteWorkflowResponseTypeDef",
    "DeltaTargetOutputTypeDef",
    "DeltaTargetTypeDef",
    "DescribeConnectionTypeRequestTypeDef",
    "DescribeConnectionTypeResponseTypeDef",
    "DescribeEntityRequestPaginateTypeDef",
    "DescribeEntityRequestTypeDef",
    "DescribeEntityResponseTypeDef",
    "DescribeInboundIntegrationsRequestTypeDef",
    "DescribeInboundIntegrationsResponseTypeDef",
    "DescribeIntegrationsRequestTypeDef",
    "DescribeIntegrationsResponseTypeDef",
    "DevEndpointCustomLibrariesTypeDef",
    "DevEndpointTypeDef",
    "DirectJDBCSourceOutputTypeDef",
    "DirectJDBCSourceTypeDef",
    "DirectJDBCSourceUnionTypeDef",
    "DirectKafkaSourceOutputTypeDef",
    "DirectKafkaSourceTypeDef",
    "DirectKafkaSourceUnionTypeDef",
    "DirectKinesisSourceOutputTypeDef",
    "DirectKinesisSourceTypeDef",
    "DirectKinesisSourceUnionTypeDef",
    "DirectSchemaChangePolicyTypeDef",
    "DisassociateGlossaryTermsRequestTypeDef",
    "DisassociateGlossaryTermsResponseTypeDef",
    "DistributionDataOutputTypeDef",
    "DistributionDataTypeDef",
    "DistributionDataUnionTypeDef",
    "DistributionResultsOptionsTypeDef",
    "DoubleColumnStatisticsDataTypeDef",
    "DropDuplicatesOutputTypeDef",
    "DropDuplicatesTypeDef",
    "DropDuplicatesUnionTypeDef",
    "DropFieldsOutputTypeDef",
    "DropFieldsTypeDef",
    "DropFieldsUnionTypeDef",
    "DropNullFieldsOutputTypeDef",
    "DropNullFieldsTypeDef",
    "DropNullFieldsUnionTypeDef",
    "DynamicTransformOutputTypeDef",
    "DynamicTransformTypeDef",
    "DynamicTransformUnionTypeDef",
    "DynamoDBCatalogSourceTypeDef",
    "DynamoDBELTConnectorSourceOutputTypeDef",
    "DynamoDBELTConnectorSourceTypeDef",
    "DynamoDBELTConnectorSourceUnionTypeDef",
    "DynamoDBTargetTypeDef",
    "EdgeTypeDef",
    "EncryptionAtRestTypeDef",
    "EncryptionConfigurationOutputTypeDef",
    "EncryptionConfigurationTypeDef",
    "EncryptionConfigurationUnionTypeDef",
    "EntityConfigurationOutputTypeDef",
    "EntityConfigurationTypeDef",
    "EntityTypeDef",
    "ErrorDetailTypeDef",
    "ErrorDetailsTypeDef",
    "EvaluateDataQualityMultiFrameOutputTypeDef",
    "EvaluateDataQualityMultiFrameTypeDef",
    "EvaluateDataQualityMultiFrameUnionTypeDef",
    "EvaluateDataQualityOutputTypeDef",
    "EvaluateDataQualityTypeDef",
    "EvaluateDataQualityUnionTypeDef",
    "EvaluationMetricsTypeDef",
    "EventBatchingConditionTypeDef",
    "ExecutionAttemptTypeDef",
    "ExecutionPropertyTypeDef",
    "ExportEncryptionConfigurationTypeDef",
    "ExportLabelsTaskRunPropertiesTypeDef",
    "ExtractedParameterTypeDef",
    "FederatedCatalogTypeDef",
    "FederatedDatabaseTypeDef",
    "FederatedTableTypeDef",
    "FieldDefinitionOutputTypeDef",
    "FieldDefinitionTypeDef",
    "FieldTypeDef",
    "FillMissingValuesOutputTypeDef",
    "FillMissingValuesTypeDef",
    "FillMissingValuesUnionTypeDef",
    "FilterConfigurationOutputTypeDef",
    "FilterConfigurationTypeDef",
    "FilterExpressionOutputTypeDef",
    "FilterExpressionTypeDef",
    "FilterExpressionUnionTypeDef",
    "FilterOutputTypeDef",
    "FilterOverridesOutputTypeDef",
    "FilterOverridesTypeDef",
    "FilterStringConfigurationTypeDef",
    "FilterTypeDef",
    "FilterUnionTypeDef",
    "FilterValueOutputTypeDef",
    "FilterValueTypeDef",
    "FilterValueUnionTypeDef",
    "FindMatchesMetricsTypeDef",
    "FindMatchesParametersTypeDef",
    "FindMatchesTaskRunPropertiesTypeDef",
    "FormTypeItemTypeDef",
    "GetAssetInputTypeDef",
    "GetAssetOutputTypeDef",
    "GetAssetTypeRequestTypeDef",
    "GetAssetTypeResponseTypeDef",
    "GetBlueprintRequestTypeDef",
    "GetBlueprintResponseTypeDef",
    "GetBlueprintRunRequestTypeDef",
    "GetBlueprintRunResponseTypeDef",
    "GetBlueprintRunsRequestTypeDef",
    "GetBlueprintRunsResponseTypeDef",
    "GetCatalogDiscoveryOutputTypeDef",
    "GetCatalogImportStatusRequestTypeDef",
    "GetCatalogImportStatusResponseTypeDef",
    "GetCatalogRequestTypeDef",
    "GetCatalogResponseTypeDef",
    "GetCatalogsRequestTypeDef",
    "GetCatalogsResponseTypeDef",
    "GetClassifierRequestTypeDef",
    "GetClassifierResponseTypeDef",
    "GetClassifiersRequestPaginateTypeDef",
    "GetClassifiersRequestTypeDef",
    "GetClassifiersResponseTypeDef",
    "GetColumnStatisticsForPartitionRequestTypeDef",
    "GetColumnStatisticsForPartitionResponseTypeDef",
    "GetColumnStatisticsForTableRequestTypeDef",
    "GetColumnStatisticsForTableResponseTypeDef",
    "GetColumnStatisticsTaskRunRequestTypeDef",
    "GetColumnStatisticsTaskRunResponseTypeDef",
    "GetColumnStatisticsTaskRunsRequestTypeDef",
    "GetColumnStatisticsTaskRunsResponseTypeDef",
    "GetColumnStatisticsTaskSettingsRequestTypeDef",
    "GetColumnStatisticsTaskSettingsResponseTypeDef",
    "GetConnectionRequestTypeDef",
    "GetConnectionResponseTypeDef",
    "GetConnectionsFilterTypeDef",
    "GetConnectionsRequestPaginateTypeDef",
    "GetConnectionsRequestTypeDef",
    "GetConnectionsResponseTypeDef",
    "GetCrawlerMetricsRequestPaginateTypeDef",
    "GetCrawlerMetricsRequestTypeDef",
    "GetCrawlerMetricsResponseTypeDef",
    "GetCrawlerRequestTypeDef",
    "GetCrawlerResponseTypeDef",
    "GetCrawlersRequestPaginateTypeDef",
    "GetCrawlersRequestTypeDef",
    "GetCrawlersResponseTypeDef",
    "GetCustomEntityTypeRequestTypeDef",
    "GetCustomEntityTypeResponseTypeDef",
    "GetDashboardUrlRequestTypeDef",
    "GetDashboardUrlResponseTypeDef",
    "GetDataCatalogEncryptionSettingsRequestTypeDef",
    "GetDataCatalogEncryptionSettingsResponseTypeDef",
    "GetDataCatalogExportConfigurationOutputTypeDef",
    "GetDataQualityEvaluationConfigRequestTypeDef",
    "GetDataQualityEvaluationConfigResponseTypeDef",
    "GetDataQualityModelRequestTypeDef",
    "GetDataQualityModelResponseTypeDef",
    "GetDataQualityModelResultRequestTypeDef",
    "GetDataQualityModelResultResponseTypeDef",
    "GetDataQualityResultRequestTypeDef",
    "GetDataQualityResultResponseTypeDef",
    "GetDataQualityResultV2RequestTypeDef",
    "GetDataQualityResultV2ResponseTypeDef",
    "GetDataQualityRuleRecommendationRunRequestTypeDef",
    "GetDataQualityRuleRecommendationRunResponseTypeDef",
    "GetDataQualityRulesetEvaluationRunRequestTypeDef",
    "GetDataQualityRulesetEvaluationRunResponseTypeDef",
    "GetDataQualityRulesetRequestTypeDef",
    "GetDataQualityRulesetResponseTypeDef",
    "GetDatabaseRequestTypeDef",
    "GetDatabaseResponseTypeDef",
    "GetDatabasesRequestPaginateTypeDef",
    "GetDatabasesRequestTypeDef",
    "GetDatabasesResponseTypeDef",
    "GetDataflowGraphRequestTypeDef",
    "GetDataflowGraphResponseTypeDef",
    "GetDevEndpointRequestTypeDef",
    "GetDevEndpointResponseTypeDef",
    "GetDevEndpointsRequestPaginateTypeDef",
    "GetDevEndpointsRequestTypeDef",
    "GetDevEndpointsResponseTypeDef",
    "GetEntityRecordsRequestTypeDef",
    "GetEntityRecordsResponseTypeDef",
    "GetFormTypeRequestTypeDef",
    "GetFormTypeResponseTypeDef",
    "GetGlossaryRequestTypeDef",
    "GetGlossaryResponseTypeDef",
    "GetGlossaryTermRequestTypeDef",
    "GetGlossaryTermResponseTypeDef",
    "GetGlueIdentityCenterConfigurationResponseTypeDef",
    "GetIntegrationResourcePropertyRequestTypeDef",
    "GetIntegrationResourcePropertyResponseTypeDef",
    "GetIntegrationTablePropertiesRequestTypeDef",
    "GetIntegrationTablePropertiesResponseTypeDef",
    "GetJobBookmarkRequestTypeDef",
    "GetJobBookmarkResponseTypeDef",
    "GetJobRequestTypeDef",
    "GetJobResponseTypeDef",
    "GetJobRunRequestTypeDef",
    "GetJobRunResponseTypeDef",
    "GetJobRunsRequestPaginateTypeDef",
    "GetJobRunsRequestTypeDef",
    "GetJobRunsResponseTypeDef",
    "GetJobUpgradeAnalysisRequestTypeDef",
    "GetJobUpgradeAnalysisResponseTypeDef",
    "GetJobsRequestPaginateTypeDef",
    "GetJobsRequestTypeDef",
    "GetJobsResponsePaginatorTypeDef",
    "GetJobsResponseTypeDef",
    "GetLineageNodeRequestTypeDef",
    "GetLineageNodeResponseTypeDef",
    "GetMLTaskRunRequestTypeDef",
    "GetMLTaskRunResponseTypeDef",
    "GetMLTaskRunsRequestTypeDef",
    "GetMLTaskRunsResponseTypeDef",
    "GetMLTransformRequestTypeDef",
    "GetMLTransformResponseTypeDef",
    "GetMLTransformsRequestTypeDef",
    "GetMLTransformsResponseTypeDef",
    "GetMappingRequestTypeDef",
    "GetMappingResponseTypeDef",
    "GetMaterializedViewRefreshTaskRunRequestTypeDef",
    "GetMaterializedViewRefreshTaskRunResponseTypeDef",
    "GetPartitionIndexesRequestPaginateTypeDef",
    "GetPartitionIndexesRequestTypeDef",
    "GetPartitionIndexesResponseTypeDef",
    "GetPartitionRequestTypeDef",
    "GetPartitionResponseTypeDef",
    "GetPartitionsRequestPaginateTypeDef",
    "GetPartitionsRequestTypeDef",
    "GetPartitionsResponseTypeDef",
    "GetPlanRequestTypeDef",
    "GetPlanResponseTypeDef",
    "GetRegistryInputTypeDef",
    "GetRegistryResponseTypeDef",
    "GetResourcePoliciesRequestPaginateTypeDef",
    "GetResourcePoliciesRequestTypeDef",
    "GetResourcePoliciesResponseTypeDef",
    "GetResourcePolicyRequestTypeDef",
    "GetResourcePolicyResponseTypeDef",
    "GetSchemaByDefinitionInputTypeDef",
    "GetSchemaByDefinitionResponseTypeDef",
    "GetSchemaInputTypeDef",
    "GetSchemaResponseTypeDef",
    "GetSchemaVersionInputTypeDef",
    "GetSchemaVersionResponseTypeDef",
    "GetSchemaVersionsDiffInputTypeDef",
    "GetSchemaVersionsDiffResponseTypeDef",
    "GetSecurityConfigurationRequestTypeDef",
    "GetSecurityConfigurationResponseTypeDef",
    "GetSecurityConfigurationsRequestPaginateTypeDef",
    "GetSecurityConfigurationsRequestTypeDef",
    "GetSecurityConfigurationsResponseTypeDef",
    "GetSessionEndpointRequestTypeDef",
    "GetSessionEndpointResponseTypeDef",
    "GetSessionRequestTypeDef",
    "GetSessionResponseTypeDef",
    "GetStatementRequestTypeDef",
    "GetStatementResponseTypeDef",
    "GetSystemLogsForJobRunRequestTypeDef",
    "GetSystemLogsForJobRunResponseTypeDef",
    "GetSystemLogsForSessionRequestTypeDef",
    "GetSystemLogsForSessionResponseTypeDef",
    "GetSystemTableRequestTypeDef",
    "GetSystemTableResponseTypeDef",
    "GetTableOptimizerRequestTypeDef",
    "GetTableOptimizerResponseTypeDef",
    "GetTableRequestTypeDef",
    "GetTableResponseTypeDef",
    "GetTableVersionRequestTypeDef",
    "GetTableVersionResponseTypeDef",
    "GetTableVersionsRequestPaginateTypeDef",
    "GetTableVersionsRequestTypeDef",
    "GetTableVersionsResponsePaginatorTypeDef",
    "GetTableVersionsResponseTypeDef",
    "GetTablesRequestPaginateTypeDef",
    "GetTablesRequestTypeDef",
    "GetTablesResponsePaginatorTypeDef",
    "GetTablesResponseTypeDef",
    "GetTagsRequestTypeDef",
    "GetTagsResponseTypeDef",
    "GetTriggerRequestTypeDef",
    "GetTriggerResponseTypeDef",
    "GetTriggersRequestPaginateTypeDef",
    "GetTriggersRequestTypeDef",
    "GetTriggersResponseTypeDef",
    "GetUnfilteredPartitionMetadataRequestTypeDef",
    "GetUnfilteredPartitionMetadataResponseTypeDef",
    "GetUnfilteredPartitionsMetadataRequestTypeDef",
    "GetUnfilteredPartitionsMetadataResponseTypeDef",
    "GetUnfilteredTableMetadataRequestTypeDef",
    "GetUnfilteredTableMetadataResponseTypeDef",
    "GetUsageProfileRequestTypeDef",
    "GetUsageProfileResponseTypeDef",
    "GetUserDefinedFunctionRequestTypeDef",
    "GetUserDefinedFunctionResponseTypeDef",
    "GetUserDefinedFunctionsRequestPaginateTypeDef",
    "GetUserDefinedFunctionsRequestTypeDef",
    "GetUserDefinedFunctionsResponseTypeDef",
    "GetWorkflowRequestTypeDef",
    "GetWorkflowResponseTypeDef",
    "GetWorkflowRunPropertiesRequestTypeDef",
    "GetWorkflowRunPropertiesResponseTypeDef",
    "GetWorkflowRunRequestTypeDef",
    "GetWorkflowRunResponseTypeDef",
    "GetWorkflowRunsRequestPaginateTypeDef",
    "GetWorkflowRunsRequestTypeDef",
    "GetWorkflowRunsResponseTypeDef",
    "GlossaryItemTypeDef",
    "GlossaryTermItemTypeDef",
    "GluePolicyTypeDef",
    "GlueSchemaOutputTypeDef",
    "GlueSchemaTypeDef",
    "GlueSchemaUnionTypeDef",
    "GlueStudioSchemaColumnTypeDef",
    "GlueTableOutputTypeDef",
    "GlueTableTypeDef",
    "GlueTableUnionTypeDef",
    "GovernedCatalogSourceTypeDef",
    "GovernedCatalogTargetOutputTypeDef",
    "GovernedCatalogTargetTypeDef",
    "GovernedCatalogTargetUnionTypeDef",
    "GrokClassifierTypeDef",
    "GroupFiltersOutputTypeDef",
    "GroupFiltersTypeDef",
    "GroupFiltersUnionTypeDef",
    "HudiTargetOutputTypeDef",
    "HudiTargetTypeDef",
    "IcebergCompactionConfigurationTypeDef",
    "IcebergCompactionMetricsTypeDef",
    "IcebergEncryptedKeyTypeDef",
    "IcebergInputTypeDef",
    "IcebergOptimizationPropertiesOutputTypeDef",
    "IcebergOptimizationPropertiesTypeDef",
    "IcebergOrphanFileDeletionConfigurationTypeDef",
    "IcebergOrphanFileDeletionMetricsTypeDef",
    "IcebergPartitionFieldTypeDef",
    "IcebergPartitionSpecOutputTypeDef",
    "IcebergPartitionSpecTypeDef",
    "IcebergPartitionSpecUnionTypeDef",
    "IcebergRetentionConfigurationTypeDef",
    "IcebergRetentionMetricsTypeDef",
    "IcebergSchemaOutputTypeDef",
    "IcebergSchemaTypeDef",
    "IcebergSchemaUnionTypeDef",
    "IcebergSortFieldTypeDef",
    "IcebergSortOrderOutputTypeDef",
    "IcebergSortOrderTypeDef",
    "IcebergSortOrderUnionTypeDef",
    "IcebergStructFieldOutputTypeDef",
    "IcebergStructFieldTypeDef",
    "IcebergStructFieldUnionTypeDef",
    "IcebergTableMetadataTypeDef",
    "IcebergTableUpdateTypeDef",
    "IcebergTargetOutputTypeDef",
    "IcebergTargetTypeDef",
    "ImportCatalogToGlueRequestTypeDef",
    "ImportLabelsTaskRunPropertiesTypeDef",
    "InboundIntegrationTypeDef",
    "IntegrationConfigOutputTypeDef",
    "IntegrationConfigTypeDef",
    "IntegrationConfigUnionTypeDef",
    "IntegrationErrorTypeDef",
    "IntegrationFilterTypeDef",
    "IntegrationPartitionTypeDef",
    "IntegrationResourcePropertyFilterTypeDef",
    "IntegrationResourcePropertyTypeDef",
    "IntegrationTablePropertiesFilterTypeDef",
    "IntegrationTablePropertiesTypeDef",
    "IntegrationTypeDef",
    "ItemErrorTypeDef",
    "IterableFormEntryTypeDef",
    "IterableFormItemTypeDef",
    "IterableFormListItemTypeDef",
    "JDBCConnectorOptionsOutputTypeDef",
    "JDBCConnectorOptionsTypeDef",
    "JDBCConnectorOptionsUnionTypeDef",
    "JDBCConnectorSourceOutputTypeDef",
    "JDBCConnectorSourceTypeDef",
    "JDBCConnectorSourceUnionTypeDef",
    "JDBCConnectorTargetOutputTypeDef",
    "JDBCConnectorTargetTypeDef",
    "JDBCConnectorTargetUnionTypeDef",
    "JWTBearerPropertiesTypeDef",
    "JdbcTargetOutputTypeDef",
    "JdbcTargetTypeDef",
    "JobBookmarkEntryTypeDef",
    "JobBookmarksEncryptionTypeDef",
    "JobCommandTypeDef",
    "JobNodeDetailsTypeDef",
    "JobPaginatorTypeDef",
    "JobRunTypeDef",
    "JobTypeDef",
    "JobUpdateTypeDef",
    "JoinColumnOutputTypeDef",
    "JoinColumnTypeDef",
    "JoinColumnUnionTypeDef",
    "JoinOutputTypeDef",
    "JoinTypeDef",
    "JoinUnionTypeDef",
    "JsonClassifierTypeDef",
    "KafkaStreamingSourceOptionsOutputTypeDef",
    "KafkaStreamingSourceOptionsTypeDef",
    "KafkaStreamingSourceOptionsUnionTypeDef",
    "KeySchemaElementTypeDef",
    "KinesisStreamingSourceOptionsOutputTypeDef",
    "KinesisStreamingSourceOptionsTypeDef",
    "KinesisStreamingSourceOptionsUnionTypeDef",
    "LabelingSetGenerationTaskRunPropertiesTypeDef",
    "LakeFormationConfigurationTypeDef",
    "LastActiveDefinitionTypeDef",
    "LastCrawlInfoTypeDef",
    "LineageConfigurationTypeDef",
    "LineageExportResultTypeDef",
    "LineageExportTypeDef",
    "LineageFormTypeDef",
    "LineageNodeReferenceTypeDef",
    "LineageSyncConfigurationTypeDef",
    "LineageTargetTypeDef",
    "ListAssetTypesRequestPaginateTypeDef",
    "ListAssetTypesRequestTypeDef",
    "ListAssetTypesResponseTypeDef",
    "ListBlueprintsRequestPaginateTypeDef",
    "ListBlueprintsRequestTypeDef",
    "ListBlueprintsResponseTypeDef",
    "ListColumnStatisticsTaskRunsRequestTypeDef",
    "ListColumnStatisticsTaskRunsResponseTypeDef",
    "ListConnectionTypesRequestPaginateTypeDef",
    "ListConnectionTypesRequestTypeDef",
    "ListConnectionTypesResponseTypeDef",
    "ListCrawlersRequestTypeDef",
    "ListCrawlersResponseTypeDef",
    "ListCrawlsRequestTypeDef",
    "ListCrawlsResponseTypeDef",
    "ListCustomEntityTypesRequestTypeDef",
    "ListCustomEntityTypesResponseTypeDef",
    "ListDataQualityEvaluationConfigsRequestPaginateTypeDef",
    "ListDataQualityEvaluationConfigsRequestTypeDef",
    "ListDataQualityEvaluationConfigsResponseTypeDef",
    "ListDataQualityResultsRequestTypeDef",
    "ListDataQualityResultsResponseTypeDef",
    "ListDataQualityResultsV2RequestPaginateTypeDef",
    "ListDataQualityResultsV2RequestTypeDef",
    "ListDataQualityResultsV2ResponseTypeDef",
    "ListDataQualityRuleRecommendationRunsRequestTypeDef",
    "ListDataQualityRuleRecommendationRunsResponseTypeDef",
    "ListDataQualityRulesetEvaluationRunsRequestTypeDef",
    "ListDataQualityRulesetEvaluationRunsResponseTypeDef",
    "ListDataQualityRulesetsRequestTypeDef",
    "ListDataQualityRulesetsResponseTypeDef",
    "ListDataQualityStatisticAnnotationsRequestTypeDef",
    "ListDataQualityStatisticAnnotationsResponseTypeDef",
    "ListDataQualityStatisticsRequestTypeDef",
    "ListDataQualityStatisticsResponseTypeDef",
    "ListDevEndpointsRequestTypeDef",
    "ListDevEndpointsResponseTypeDef",
    "ListEntitiesRequestPaginateTypeDef",
    "ListEntitiesRequestTypeDef",
    "ListEntitiesResponseTypeDef",
    "ListFormTypesRequestPaginateTypeDef",
    "ListFormTypesRequestTypeDef",
    "ListFormTypesResponseTypeDef",
    "ListGlossariesRequestPaginateTypeDef",
    "ListGlossariesRequestTypeDef",
    "ListGlossariesResponseTypeDef",
    "ListGlossaryTermsRequestPaginateTypeDef",
    "ListGlossaryTermsRequestTypeDef",
    "ListGlossaryTermsResponseTypeDef",
    "ListIntegrationResourcePropertiesRequestTypeDef",
    "ListIntegrationResourcePropertiesResponseTypeDef",
    "ListIntegrationTablePropertiesRequestTypeDef",
    "ListIntegrationTablePropertiesResponseTypeDef",
    "ListIterableFormsRequestPaginateTypeDef",
    "ListIterableFormsRequestTypeDef",
    "ListIterableFormsResponseTypeDef",
    "ListJobsRequestPaginateTypeDef",
    "ListJobsRequestTypeDef",
    "ListJobsResponseTypeDef",
    "ListMLTransformsRequestTypeDef",
    "ListMLTransformsResponseTypeDef",
    "ListMaterializedViewRefreshTaskRunsRequestPaginateTypeDef",
    "ListMaterializedViewRefreshTaskRunsRequestTypeDef",
    "ListMaterializedViewRefreshTaskRunsResponseTypeDef",
    "ListRegistriesInputPaginateTypeDef",
    "ListRegistriesInputTypeDef",
    "ListRegistriesResponseTypeDef",
    "ListSchemaVersionsInputPaginateTypeDef",
    "ListSchemaVersionsInputTypeDef",
    "ListSchemaVersionsResponseTypeDef",
    "ListSchemasInputPaginateTypeDef",
    "ListSchemasInputTypeDef",
    "ListSchemasResponseTypeDef",
    "ListSessionsRequestTypeDef",
    "ListSessionsResponseTypeDef",
    "ListStatementsRequestTypeDef",
    "ListStatementsResponseTypeDef",
    "ListTableOptimizerRunsRequestPaginateTypeDef",
    "ListTableOptimizerRunsRequestTypeDef",
    "ListTableOptimizerRunsResponseTypeDef",
    "ListTriggersRequestPaginateTypeDef",
    "ListTriggersRequestTypeDef",
    "ListTriggersResponseTypeDef",
    "ListUsageProfilesRequestPaginateTypeDef",
    "ListUsageProfilesRequestTypeDef",
    "ListUsageProfilesResponseTypeDef",
    "ListWorkflowsRequestPaginateTypeDef",
    "ListWorkflowsRequestTypeDef",
    "ListWorkflowsResponseTypeDef",
    "LocationTypeDef",
    "LongColumnStatisticsDataTypeDef",
    "MLTransformTypeDef",
    "MLUserDataEncryptionTypeDef",
    "ManagedCrawlerDetailsTypeDef",
    "MappingEntryTypeDef",
    "MappingOutputTypeDef",
    "MappingPaginatorTypeDef",
    "MappingTypeDef",
    "MappingUnionTypeDef",
    "MaterializedViewRefreshTaskRunTypeDef",
    "MergeOutputTypeDef",
    "MergeTypeDef",
    "MergeUnionTypeDef",
    "MetadataInfoTypeDef",
    "MetadataKeyValuePairTypeDef",
    "MetricBasedObservationOutputTypeDef",
    "MetricBasedObservationTypeDef",
    "MetricBasedObservationUnionTypeDef",
    "MicrosoftSQLServerCatalogSourceTypeDef",
    "MicrosoftSQLServerCatalogTargetOutputTypeDef",
    "MicrosoftSQLServerCatalogTargetTypeDef",
    "MicrosoftSQLServerCatalogTargetUnionTypeDef",
    "ModifyIntegrationRequestTypeDef",
    "ModifyIntegrationResponseTypeDef",
    "MongoDBTargetTypeDef",
    "MySQLCatalogSourceTypeDef",
    "MySQLCatalogTargetOutputTypeDef",
    "MySQLCatalogTargetTypeDef",
    "MySQLCatalogTargetUnionTypeDef",
    "NodeTypeDef",
    "NotificationPropertyTypeDef",
    "NullCheckBoxListTypeDef",
    "NullValueFieldTypeDef",
    "OAuth2ClientApplicationTypeDef",
    "OAuth2CredentialsTypeDef",
    "OAuth2PropertiesInputTypeDef",
    "OAuth2PropertiesTypeDef",
    "ObservationResultsOptionsTypeDef",
    "OffsetConfigurationTypeDef",
    "OpenTableFormatInputTypeDef",
    "OptionTypeDef",
    "OracleSQLCatalogSourceTypeDef",
    "OracleSQLCatalogTargetOutputTypeDef",
    "OracleSQLCatalogTargetTypeDef",
    "OracleSQLCatalogTargetUnionTypeDef",
    "OrderTypeDef",
    "OrphanFileDeletionConfigurationTypeDef",
    "OrphanFileDeletionMetricsTypeDef",
    "OtherMetadataValueListItemTypeDef",
    "PIIDetectionOutputTypeDef",
    "PIIDetectionTypeDef",
    "PIIDetectionUnionTypeDef",
    "PaginationConfigurationTypeDef",
    "PaginatorConfigTypeDef",
    "PartitionErrorTypeDef",
    "PartitionIndexDescriptorTypeDef",
    "PartitionIndexTypeDef",
    "PartitionInputTypeDef",
    "PartitionTypeDef",
    "PartitionValueListOutputTypeDef",
    "PartitionValueListTypeDef",
    "PartitionValueListUnionTypeDef",
    "PhysicalConnectionRequirementsOutputTypeDef",
    "PhysicalConnectionRequirementsTypeDef",
    "PhysicalConnectionRequirementsUnionTypeDef",
    "PostLineageEventRequestTypeDef",
    "PostgreSQLCatalogSourceTypeDef",
    "PostgreSQLCatalogTargetOutputTypeDef",
    "PostgreSQLCatalogTargetTypeDef",
    "PostgreSQLCatalogTargetUnionTypeDef",
    "PredecessorTypeDef",
    "PredicateOutputTypeDef",
    "PredicateTypeDef",
    "PredicateUnionTypeDef",
    "PrincipalPermissionsOutputTypeDef",
    "PrincipalPermissionsTypeDef",
    "PrincipalPermissionsUnionTypeDef",
    "ProfileConfigurationOutputTypeDef",
    "ProfileConfigurationTypeDef",
    "ProfileConfigurationUnionTypeDef",
    "ProfilingResultsOptionsTypeDef",
    "PropertyPredicateTypeDef",
    "PropertyTypeDef",
    "PublishDataQualityResultV2RequestTypeDef",
    "PublishDataQualityResultV2ResponseTypeDef",
    "PutAssetRequestTypeDef",
    "PutAssetResponseTypeDef",
    "PutAttachmentRequestTypeDef",
    "PutAttachmentResponseTypeDef",
    "PutCatalogDiscoveryInputTypeDef",
    "PutCatalogDiscoveryOutputTypeDef",
    "PutDataCatalogEncryptionSettingsRequestTypeDef",
    "PutDataCatalogExportConfigurationInputTypeDef",
    "PutDataCatalogExportConfigurationOutputTypeDef",
    "PutDataQualityProfileAnnotationRequestTypeDef",
    "PutFormTypeRequestTypeDef",
    "PutFormTypeResponseTypeDef",
    "PutResourcePolicyRequestTypeDef",
    "PutResourcePolicyResponseTypeDef",
    "PutSchemaVersionMetadataInputTypeDef",
    "PutSchemaVersionMetadataResponseTypeDef",
    "PutWorkflowRunPropertiesRequestTypeDef",
    "QuerySchemaVersionMetadataInputTypeDef",
    "QuerySchemaVersionMetadataResponseTypeDef",
    "QuerySessionContextTypeDef",
    "RLSPropertiesTypeDef",
    "RecipeActionOutputTypeDef",
    "RecipeActionTypeDef",
    "RecipeActionUnionTypeDef",
    "RecipeOutputTypeDef",
    "RecipeReferenceTypeDef",
    "RecipeStepOutputTypeDef",
    "RecipeStepTypeDef",
    "RecipeStepUnionTypeDef",
    "RecipeTypeDef",
    "RecipeUnionTypeDef",
    "RecrawlPolicyTypeDef",
    "RedshiftSourceTypeDef",
    "RedshiftTargetOutputTypeDef",
    "RedshiftTargetTypeDef",
    "RedshiftTargetUnionTypeDef",
    "RegisterConnectionTypeRequestTypeDef",
    "RegisterConnectionTypeResponseTypeDef",
    "RegisterSchemaVersionInputTypeDef",
    "RegisterSchemaVersionResponseTypeDef",
    "RegistryIdTypeDef",
    "RegistryListItemTypeDef",
    "RelationalCatalogSourceTypeDef",
    "RemoveSchemaVersionMetadataInputTypeDef",
    "RemoveSchemaVersionMetadataResponseTypeDef",
    "RenameFieldOutputTypeDef",
    "RenameFieldTypeDef",
    "RenameFieldUnionTypeDef",
    "ResetJobBookmarkRequestTypeDef",
    "ResetJobBookmarkResponseTypeDef",
    "ResourceUriOutputTypeDef",
    "ResourceUriTypeDef",
    "ResourceUriUnionTypeDef",
    "ResponseConfigurationTypeDef",
    "ResponseExtractionMappingTypeDef",
    "ResponseMetadataTypeDef",
    "RestConfigurationOutputTypeDef",
    "RestConfigurationTypeDef",
    "RestConfigurationUnionTypeDef",
    "ResumeWorkflowRunRequestTypeDef",
    "ResumeWorkflowRunResponseTypeDef",
    "RetentionConfigurationTypeDef",
    "RetentionMetricsTypeDef",
    "RouteOutputTypeDef",
    "RouteTypeDef",
    "RouteUnionTypeDef",
    "RowLevelResultsOptionsTypeDef",
    "RunIdentifierTypeDef",
    "RunMetricsTypeDef",
    "RunStatementRequestTypeDef",
    "RunStatementResponseTypeDef",
    "S3CatalogDeltaSourceOutputTypeDef",
    "S3CatalogDeltaSourceTypeDef",
    "S3CatalogDeltaSourceUnionTypeDef",
    "S3CatalogHudiSourceOutputTypeDef",
    "S3CatalogHudiSourceTypeDef",
    "S3CatalogHudiSourceUnionTypeDef",
    "S3CatalogIcebergSourceOutputTypeDef",
    "S3CatalogIcebergSourceTypeDef",
    "S3CatalogIcebergSourceUnionTypeDef",
    "S3CatalogSourceTypeDef",
    "S3CatalogTargetOutputTypeDef",
    "S3CatalogTargetTypeDef",
    "S3CatalogTargetUnionTypeDef",
    "S3CsvSourceOutputTypeDef",
    "S3CsvSourceTypeDef",
    "S3CsvSourceUnionTypeDef",
    "S3DeltaCatalogTargetOutputTypeDef",
    "S3DeltaCatalogTargetTypeDef",
    "S3DeltaCatalogTargetUnionTypeDef",
    "S3DeltaDirectTargetOutputTypeDef",
    "S3DeltaDirectTargetTypeDef",
    "S3DeltaDirectTargetUnionTypeDef",
    "S3DeltaSourceOutputTypeDef",
    "S3DeltaSourceTypeDef",
    "S3DeltaSourceUnionTypeDef",
    "S3DirectSourceAdditionalOptionsTypeDef",
    "S3DirectTargetOutputTypeDef",
    "S3DirectTargetTypeDef",
    "S3DirectTargetUnionTypeDef",
    "S3EncryptionTypeDef",
    "S3ExcelSourceOutputTypeDef",
    "S3ExcelSourceTypeDef",
    "S3ExcelSourceUnionTypeDef",
    "S3GlueParquetTargetOutputTypeDef",
    "S3GlueParquetTargetTypeDef",
    "S3GlueParquetTargetUnionTypeDef",
    "S3HudiCatalogTargetOutputTypeDef",
    "S3HudiCatalogTargetTypeDef",
    "S3HudiCatalogTargetUnionTypeDef",
    "S3HudiDirectTargetOutputTypeDef",
    "S3HudiDirectTargetTypeDef",
    "S3HudiDirectTargetUnionTypeDef",
    "S3HudiSourceOutputTypeDef",
    "S3HudiSourceTypeDef",
    "S3HudiSourceUnionTypeDef",
    "S3HyperDirectTargetOutputTypeDef",
    "S3HyperDirectTargetTypeDef",
    "S3HyperDirectTargetUnionTypeDef",
    "S3IcebergCatalogTargetOutputTypeDef",
    "S3IcebergCatalogTargetTypeDef",
    "S3IcebergCatalogTargetUnionTypeDef",
    "S3IcebergDirectTargetOutputTypeDef",
    "S3IcebergDirectTargetTypeDef",
    "S3IcebergDirectTargetUnionTypeDef",
    "S3JsonSourceOutputTypeDef",
    "S3JsonSourceTypeDef",
    "S3JsonSourceUnionTypeDef",
    "S3ParquetSourceOutputTypeDef",
    "S3ParquetSourceTypeDef",
    "S3ParquetSourceUnionTypeDef",
    "S3SourceAdditionalOptionsTypeDef",
    "S3TablesConfigurationResultTypeDef",
    "S3TablesConfigurationTypeDef",
    "S3TablesExportStateTypeDef",
    "S3TargetOutputTypeDef",
    "S3TargetTypeDef",
    "ScheduleTypeDef",
    "SchemaChangePolicyTypeDef",
    "SchemaColumnTypeDef",
    "SchemaIdTypeDef",
    "SchemaListItemTypeDef",
    "SchemaReferenceTypeDef",
    "SchemaVersionErrorItemTypeDef",
    "SchemaVersionListItemTypeDef",
    "SchemaVersionNumberTypeDef",
    "SearchAssetsInputPaginateTypeDef",
    "SearchAssetsInputTypeDef",
    "SearchAssetsOutputTypeDef",
    "SearchAttributeFilterTypeDef",
    "SearchFilterClausePaginatorTypeDef",
    "SearchFilterClauseTypeDef",
    "SearchFilterValueTypeDef",
    "SearchMapFilterTypeDef",
    "SearchMapFilterValueTypeDef",
    "SearchResultItemTypeDef",
    "SearchSortTypeDef",
    "SearchTablesRequestTypeDef",
    "SearchTablesResponseTypeDef",
    "SecurityConfigurationTypeDef",
    "SegmentTypeDef",
    "SelectFieldsOutputTypeDef",
    "SelectFieldsTypeDef",
    "SelectFieldsUnionTypeDef",
    "SelectFromCollectionOutputTypeDef",
    "SelectFromCollectionTypeDef",
    "SelectFromCollectionUnionTypeDef",
    "SerDeInfoOutputTypeDef",
    "SerDeInfoTypeDef",
    "SerDeInfoUnionTypeDef",
    "SessionCommandTypeDef",
    "SessionEndpointTypeDef",
    "SessionTypeDef",
    "SkewedInfoOutputTypeDef",
    "SkewedInfoTypeDef",
    "SkewedInfoUnionTypeDef",
    "SnowflakeNodeDataOutputTypeDef",
    "SnowflakeNodeDataTypeDef",
    "SnowflakeNodeDataUnionTypeDef",
    "SnowflakeSourceOutputTypeDef",
    "SnowflakeSourceTypeDef",
    "SnowflakeSourceUnionTypeDef",
    "SnowflakeTargetOutputTypeDef",
    "SnowflakeTargetTypeDef",
    "SnowflakeTargetUnionTypeDef",
    "SortCriterionTypeDef",
    "SourceConfigurationOutputTypeDef",
    "SourceConfigurationTypeDef",
    "SourceControlDetailsTypeDef",
    "SourceProcessingPropertiesTypeDef",
    "SourceTableConfigOutputTypeDef",
    "SourceTableConfigTypeDef",
    "SourceTableConfigUnionTypeDef",
    "SparkConnectorSourceOutputTypeDef",
    "SparkConnectorSourceTypeDef",
    "SparkConnectorSourceUnionTypeDef",
    "SparkConnectorTargetOutputTypeDef",
    "SparkConnectorTargetTypeDef",
    "SparkConnectorTargetUnionTypeDef",
    "SparkSQLOutputTypeDef",
    "SparkSQLTypeDef",
    "SparkSQLUnionTypeDef",
    "SpigotOutputTypeDef",
    "SpigotTypeDef",
    "SpigotUnionTypeDef",
    "SplitFieldsOutputTypeDef",
    "SplitFieldsTypeDef",
    "SplitFieldsUnionTypeDef",
    "SqlAliasTypeDef",
    "StartBlueprintRunRequestTypeDef",
    "StartBlueprintRunResponseTypeDef",
    "StartColumnStatisticsTaskRunRequestTypeDef",
    "StartColumnStatisticsTaskRunResponseTypeDef",
    "StartColumnStatisticsTaskRunScheduleRequestTypeDef",
    "StartCrawlerRequestTypeDef",
    "StartCrawlerScheduleRequestTypeDef",
    "StartDataQualityRuleRecommendationRunRequestTypeDef",
    "StartDataQualityRuleRecommendationRunResponseTypeDef",
    "StartDataQualityRulesetEvaluationRunRequestTypeDef",
    "StartDataQualityRulesetEvaluationRunResponseTypeDef",
    "StartExportLabelsTaskRunRequestTypeDef",
    "StartExportLabelsTaskRunResponseTypeDef",
    "StartImportLabelsTaskRunRequestTypeDef",
    "StartImportLabelsTaskRunResponseTypeDef",
    "StartJobRunRequestTypeDef",
    "StartJobRunResponseTypeDef",
    "StartJobUpgradeAnalysisRequestTypeDef",
    "StartJobUpgradeAnalysisResponseTypeDef",
    "StartMLEvaluationTaskRunRequestTypeDef",
    "StartMLEvaluationTaskRunResponseTypeDef",
    "StartMLLabelingSetGenerationTaskRunRequestTypeDef",
    "StartMLLabelingSetGenerationTaskRunResponseTypeDef",
    "StartMaterializedViewRefreshTaskRunRequestTypeDef",
    "StartMaterializedViewRefreshTaskRunResponseTypeDef",
    "StartTriggerRequestTypeDef",
    "StartTriggerResponseTypeDef",
    "StartWorkflowRunRequestTypeDef",
    "StartWorkflowRunResponseTypeDef",
    "StartingEventBatchConditionTypeDef",
    "StatementOutputDataTypeDef",
    "StatementOutputTypeDef",
    "StatementTypeDef",
    "StatisticAnnotationTypeDef",
    "StatisticModelResultTypeDef",
    "StatisticSummaryOutputTypeDef",
    "StatisticSummaryTypeDef",
    "StatisticSummaryUnionTypeDef",
    "StatusDetailsPaginatorTypeDef",
    "StatusDetailsTypeDef",
    "StopColumnStatisticsTaskRunRequestTypeDef",
    "StopColumnStatisticsTaskRunScheduleRequestTypeDef",
    "StopCrawlerRequestTypeDef",
    "StopCrawlerScheduleRequestTypeDef",
    "StopJobUpgradeAnalysisRequestTypeDef",
    "StopMaterializedViewRefreshTaskRunRequestTypeDef",
    "StopSessionRequestTypeDef",
    "StopSessionResponseTypeDef",
    "StopTriggerRequestTypeDef",
    "StopTriggerResponseTypeDef",
    "StopWorkflowRunRequestTypeDef",
    "StorageDescriptorOutputTypeDef",
    "StorageDescriptorTypeDef",
    "StorageDescriptorUnionTypeDef",
    "StreamingDataPreviewOptionsTypeDef",
    "StringColumnStatisticsDataTypeDef",
    "SubObjectStatisticsTypeDef",
    "SupportedDialectTypeDef",
    "SyncConfigurationTypeDef",
    "SystemTableEncryptionConfigurationTypeDef",
    "TableErrorTypeDef",
    "TableIdentifierTypeDef",
    "TableInputTypeDef",
    "TableOptimizerConfigurationTypeDef",
    "TableOptimizerRunTypeDef",
    "TableOptimizerTypeDef",
    "TableOptimizerVpcConfigurationTypeDef",
    "TablePaginatorTypeDef",
    "TableStatusPaginatorTypeDef",
    "TableStatusTypeDef",
    "TableTypeDef",
    "TableVersionErrorTypeDef",
    "TableVersionPaginatorTypeDef",
    "TableVersionTypeDef",
    "TagResourceRequestTypeDef",
    "TagTypeDef",
    "TargetProcessingPropertiesTypeDef",
    "TargetRedshiftCatalogTypeDef",
    "TargetTableConfigOutputTypeDef",
    "TargetTableConfigTypeDef",
    "TargetTableConfigUnionTypeDef",
    "TaskRunFilterCriteriaTypeDef",
    "TaskRunPropertiesTypeDef",
    "TaskRunSortCriteriaTypeDef",
    "TaskRunTypeDef",
    "TestConnectionInputTypeDef",
    "TestConnectionRequestTypeDef",
    "TimestampFilterTypeDef",
    "TimestampTypeDef",
    "TimestampedInclusionAnnotationOutputTypeDef",
    "TimestampedInclusionAnnotationTypeDef",
    "TimestampedInclusionAnnotationUnionTypeDef",
    "TransformConfigParameterOutputTypeDef",
    "TransformConfigParameterTypeDef",
    "TransformConfigParameterUnionTypeDef",
    "TransformEncryptionTypeDef",
    "TransformFilterCriteriaTypeDef",
    "TransformParametersTypeDef",
    "TransformSortCriteriaTypeDef",
    "TriggerNodeDetailsTypeDef",
    "TriggerTypeDef",
    "TriggerUpdateTypeDef",
    "UnfilteredPartitionTypeDef",
    "UnionOutputTypeDef",
    "UnionTypeDef",
    "UnionUnionTypeDef",
    "UntagResourceRequestTypeDef",
    "UpdateAssetRequestTypeDef",
    "UpdateAssetResponseTypeDef",
    "UpdateBlueprintRequestTypeDef",
    "UpdateBlueprintResponseTypeDef",
    "UpdateCatalogRequestTypeDef",
    "UpdateClassifierRequestTypeDef",
    "UpdateColumnStatisticsForPartitionRequestTypeDef",
    "UpdateColumnStatisticsForPartitionResponseTypeDef",
    "UpdateColumnStatisticsForTableRequestTypeDef",
    "UpdateColumnStatisticsForTableResponseTypeDef",
    "UpdateColumnStatisticsTaskSettingsRequestTypeDef",
    "UpdateConnectionRequestTypeDef",
    "UpdateCrawlerRequestTypeDef",
    "UpdateCrawlerScheduleRequestTypeDef",
    "UpdateCsvClassifierRequestTypeDef",
    "UpdateDataQualityEvaluationConfigRequestTypeDef",
    "UpdateDataQualityEvaluationConfigResponseTypeDef",
    "UpdateDataQualityRulesetRequestTypeDef",
    "UpdateDataQualityRulesetResponseTypeDef",
    "UpdateDatabaseRequestTypeDef",
    "UpdateDevEndpointRequestTypeDef",
    "UpdateGlossaryRequestTypeDef",
    "UpdateGlossaryResponseTypeDef",
    "UpdateGlossaryTermRequestTypeDef",
    "UpdateGlossaryTermResponseTypeDef",
    "UpdateGlueIdentityCenterConfigurationRequestTypeDef",
    "UpdateGrokClassifierRequestTypeDef",
    "UpdateIcebergInputTypeDef",
    "UpdateIcebergTableInputTypeDef",
    "UpdateIntegrationResourcePropertyRequestTypeDef",
    "UpdateIntegrationResourcePropertyResponseTypeDef",
    "UpdateIntegrationTablePropertiesRequestTypeDef",
    "UpdateJobFromSourceControlRequestTypeDef",
    "UpdateJobFromSourceControlResponseTypeDef",
    "UpdateJobRequestTypeDef",
    "UpdateJobResponseTypeDef",
    "UpdateJsonClassifierRequestTypeDef",
    "UpdateMLTransformRequestTypeDef",
    "UpdateMLTransformResponseTypeDef",
    "UpdateOpenTableFormatInputTypeDef",
    "UpdatePartitionRequestTypeDef",
    "UpdateRegistryInputTypeDef",
    "UpdateRegistryResponseTypeDef",
    "UpdateSchemaInputTypeDef",
    "UpdateSchemaResponseTypeDef",
    "UpdateSourceControlFromJobRequestTypeDef",
    "UpdateSourceControlFromJobResponseTypeDef",
    "UpdateSystemTableRequestTypeDef",
    "UpdateTableOptimizerRequestTypeDef",
    "UpdateTableRequestTypeDef",
    "UpdateTriggerRequestTypeDef",
    "UpdateTriggerResponseTypeDef",
    "UpdateUsageProfileRequestTypeDef",
    "UpdateUsageProfileResponseTypeDef",
    "UpdateUserDefinedFunctionRequestTypeDef",
    "UpdateWorkflowRequestTypeDef",
    "UpdateWorkflowResponseTypeDef",
    "UpdateXMLClassifierRequestTypeDef",
    "UpsertRedshiftTargetOptionsOutputTypeDef",
    "UpsertRedshiftTargetOptionsTypeDef",
    "UpsertRedshiftTargetOptionsUnionTypeDef",
    "UsageProfileDefinitionTypeDef",
    "UserDefinedFunctionInputTypeDef",
    "UserDefinedFunctionTypeDef",
    "ViewDefinitionInputTypeDef",
    "ViewDefinitionTypeDef",
    "ViewRepresentationInputTypeDef",
    "ViewRepresentationTypeDef",
    "ViewValidationTypeDef",
    "WorkflowGraphTypeDef",
    "WorkflowRunStatisticsTypeDef",
    "WorkflowRunTypeDef",
    "WorkflowTypeDef",
    "XMLClassifierTypeDef",
)


class NotificationPropertyTypeDef(TypedDict):
    NotifyDelayAfter: NotRequired[int]


class AggregateOperationOutputTypeDef(TypedDict):
    Column: list[str]
    AggFunc: AggFunctionType


class AggregateOperationTypeDef(TypedDict):
    Column: Sequence[str]
    AggFunc: AggFunctionType


class AllowedValueTypeDef(TypedDict):
    Value: str
    Description: NotRequired[str]


class AmazonRedshiftAdvancedOptionTypeDef(TypedDict):
    Key: NotRequired[str]
    Value: NotRequired[str]


class OptionTypeDef(TypedDict):
    Value: NotRequired[str]
    Label: NotRequired[str]
    Description: NotRequired[str]


class AnnotationErrorTypeDef(TypedDict):
    ProfileId: NotRequired[str]
    StatisticId: NotRequired[str]
    FailureReason: NotRequired[str]


class MappingOutputTypeDef(TypedDict):
    ToKey: NotRequired[str]
    FromPath: NotRequired[list[str]]
    FromType: NotRequired[str]
    ToType: NotRequired[str]
    Dropped: NotRequired[bool]
    Children: NotRequired[list[dict[str, Any]]]


class MappingPaginatorTypeDef(TypedDict):
    ToKey: NotRequired[str]
    FromPath: NotRequired[list[str]]
    FromType: NotRequired[str]
    ToType: NotRequired[str]
    Dropped: NotRequired[bool]
    Children: NotRequired[list[dict[str, Any]]]


class AssetFormEntryTypeDef(TypedDict):
    FormTypeId: NotRequired[str]
    Content: NotRequired[str]


class AssetFormInputTypeDef(TypedDict):
    FormTypeIdentifier: NotRequired[str]
    Content: NotRequired[str]


class AssetTypeFormOutputTypeDef(TypedDict):
    FormTypeId: NotRequired[str]


class AssetTypeItemTypeDef(TypedDict):
    Id: NotRequired[str]
    Name: NotRequired[str]


class S3TablesExportStateTypeDef(TypedDict):
    Status: NotRequired[ExportStatusType]


class AssetsExportTypeDef(TypedDict):
    S3TablesExport: NotRequired[ExportSettingType]


class AssociateGlossaryTermsRequestTypeDef(TypedDict):
    AssetIdentifier: str
    GlossaryTermIdentifiers: Sequence[str]
    IterableFormName: NotRequired[str]
    ItemIdentifier: NotRequired[str]
    ClientToken: NotRequired[str]


class ResponseMetadataTypeDef(TypedDict):
    RequestId: str
    HTTPStatusCode: int
    HTTPHeaders: dict[str, str]
    RetryAttempts: int
    HostId: NotRequired[str]


class AuditContextTypeDef(TypedDict):
    AdditionalAuditContext: NotRequired[str]
    RequestedColumns: NotRequired[Sequence[str]]
    AllColumnsRequested: NotRequired[bool]


class BasicAuthenticationCredentialsTypeDef(TypedDict):
    Username: NotRequired[str]
    Password: NotRequired[str]


class CredentialBrokerPropertiesOutputTypeDef(TypedDict):
    CredentialProviderArn: NotRequired[str]
    OAuth2GrantType: NotRequired[OAuth2GrantTypeType]
    Scopes: NotRequired[list[str]]


class AuthorizationCodePropertiesTypeDef(TypedDict):
    AuthorizationCode: NotRequired[str]
    RedirectUri: NotRequired[str]


class AutoDataQualityTypeDef(TypedDict):
    IsEnabled: NotRequired[bool]
    EvaluationContext: NotRequired[str]


class AutoUpgradeMetadataTypeDef(TypedDict):
    TargetVersion: NotRequired[str]
    SourceVersion: NotRequired[str]
    Status: NotRequired[AutoUpgradeStatusType]
    AnalysisId: NotRequired[str]


class PartitionValueListOutputTypeDef(TypedDict):
    Values: list[str]


class BasicCatalogTargetOutputTypeDef(TypedDict):
    Name: str
    Inputs: list[str]
    Database: str
    Table: str
    PartitionKeys: NotRequired[list[list[str]]]


class BasicCatalogTargetTypeDef(TypedDict):
    Name: str
    Inputs: Sequence[str]
    Database: str
    Table: str
    PartitionKeys: NotRequired[Sequence[Sequence[str]]]


class BatchDeleteConnectionRequestTypeDef(TypedDict):
    ConnectionNameList: Sequence[str]
    CatalogId: NotRequired[str]


class ErrorDetailTypeDef(TypedDict):
    ErrorCode: NotRequired[str]
    ErrorMessage: NotRequired[str]


class BatchDeleteTableRequestTypeDef(TypedDict):
    DatabaseName: str
    TablesToDelete: Sequence[str]
    CatalogId: NotRequired[str]
    TransactionId: NotRequired[str]


class BatchDeleteTableVersionRequestTypeDef(TypedDict):
    DatabaseName: str
    TableName: str
    VersionIds: Sequence[str]
    CatalogId: NotRequired[str]


class BatchGetBlueprintsRequestTypeDef(TypedDict):
    Names: Sequence[str]
    IncludeBlueprint: NotRequired[bool]
    IncludeParameterSpec: NotRequired[bool]


class BatchGetCrawlersRequestTypeDef(TypedDict):
    CrawlerNames: Sequence[str]


class BatchGetCustomEntityTypesRequestTypeDef(TypedDict):
    Names: Sequence[str]


class CustomEntityTypeTypeDef(TypedDict):
    Name: str
    RegexString: str
    ContextWords: NotRequired[list[str]]


class BatchGetDataQualityResultRequestTypeDef(TypedDict):
    ResultIds: Sequence[str]


class BatchGetDataQualityResultV2RequestTypeDef(TypedDict):
    ResultIds: Sequence[str]


class BatchGetDataQualityRulesetEvaluationRunRequestTypeDef(TypedDict):
    RunIds: Sequence[str]


class BatchGetDevEndpointsRequestTypeDef(TypedDict):
    DevEndpointNames: Sequence[str]


class DevEndpointTypeDef(TypedDict):
    EndpointName: NotRequired[str]
    RoleArn: NotRequired[str]
    SecurityGroupIds: NotRequired[list[str]]
    SubnetId: NotRequired[str]
    YarnEndpointAddress: NotRequired[str]
    PrivateAddress: NotRequired[str]
    ZeppelinRemoteSparkInterpreterPort: NotRequired[int]
    PublicAddress: NotRequired[str]
    Status: NotRequired[str]
    WorkerType: NotRequired[WorkerTypeType]
    GlueVersion: NotRequired[str]
    NumberOfWorkers: NotRequired[int]
    NumberOfNodes: NotRequired[int]
    AvailabilityZone: NotRequired[str]
    VpcId: NotRequired[str]
    ExtraPythonLibsS3Path: NotRequired[str]
    ExtraJarsS3Path: NotRequired[str]
    FailureReason: NotRequired[str]
    LastUpdateStatus: NotRequired[str]
    CreatedTimestamp: NotRequired[datetime]
    LastModifiedTimestamp: NotRequired[datetime]
    PublicKey: NotRequired[str]
    PublicKeys: NotRequired[list[str]]
    SecurityConfiguration: NotRequired[str]
    Arguments: NotRequired[dict[str, str]]


class BatchGetIterableFormsRequestTypeDef(TypedDict):
    AssetIdentifier: str
    IterableFormName: str
    ItemIdentifiers: Sequence[str]


class ItemErrorTypeDef(TypedDict):
    ItemIdentifier: NotRequired[str]
    Code: NotRequired[str]
    Message: NotRequired[str]


class BatchGetJobsRequestTypeDef(TypedDict):
    JobNames: Sequence[str]


BatchGetTableOptimizerEntryTypeDef = TypedDict(
    "BatchGetTableOptimizerEntryTypeDef",
    {
        "catalogId": NotRequired[str],
        "databaseName": NotRequired[str],
        "tableName": NotRequired[str],
        "type": NotRequired[TableOptimizerTypeType],
    },
)


class BatchGetTriggersRequestTypeDef(TypedDict):
    TriggerNames: Sequence[str]


class BatchGetWorkflowsRequestTypeDef(TypedDict):
    Names: Sequence[str]
    IncludeGraph: NotRequired[bool]


class DatapointInclusionAnnotationTypeDef(TypedDict):
    ProfileId: NotRequired[str]
    StatisticId: NotRequired[str]
    InclusionAnnotation: NotRequired[InclusionAnnotationValueType]


class BatchStopJobRunRequestTypeDef(TypedDict):
    JobName: str
    JobRunIds: Sequence[str]


class BatchStopJobRunSuccessfulSubmissionTypeDef(TypedDict):
    JobName: NotRequired[str]
    JobRunId: NotRequired[str]


class BetweenConfigurationTypeDef(TypedDict):
    LowBoundKey: NotRequired[str]
    HighBoundKey: NotRequired[str]
    Template: NotRequired[str]


class BinaryColumnStatisticsDataTypeDef(TypedDict):
    MaximumLength: int
    AverageLength: float
    NumberOfNulls: int


BlobTypeDef = Union[str, bytes, IO[Any], StreamingBody]


class BlueprintDetailsTypeDef(TypedDict):
    BlueprintName: NotRequired[str]
    RunId: NotRequired[str]


class BlueprintRunTypeDef(TypedDict):
    BlueprintName: NotRequired[str]
    RunId: NotRequired[str]
    WorkflowName: NotRequired[str]
    State: NotRequired[BlueprintRunStateType]
    StartedOn: NotRequired[datetime]
    CompletedOn: NotRequired[datetime]
    ErrorMessage: NotRequired[str]
    RollbackErrorMessage: NotRequired[str]
    Parameters: NotRequired[str]
    RoleArn: NotRequired[str]


class LastActiveDefinitionTypeDef(TypedDict):
    Description: NotRequired[str]
    LastModifiedOn: NotRequired[datetime]
    ParameterSpec: NotRequired[str]
    BlueprintLocation: NotRequired[str]
    BlueprintServiceLocation: NotRequired[str]


class BooleanColumnStatisticsDataTypeDef(TypedDict):
    NumberOfTrues: int
    NumberOfFalses: int
    NumberOfNulls: int


class CancelDataQualityRuleRecommendationRunRequestTypeDef(TypedDict):
    RunId: str


class CancelDataQualityRulesetEvaluationRunRequestTypeDef(TypedDict):
    RunId: str


class CancelMLTaskRunRequestTypeDef(TypedDict):
    TransformId: str
    TaskRunId: str


class CancelStatementRequestTypeDef(TypedDict):
    SessionId: str
    Id: int
    RequestOrigin: NotRequired[str]


class CapabilitiesTypeDef(TypedDict):
    SupportedAuthenticationTypes: list[AuthenticationTypeType]
    SupportedDataOperations: list[DataOperationType]
    SupportedComputeEnvironments: list[ComputeEnvironmentType]


class CatalogDiscoveryErrorTypeDef(TypedDict):
    ErrorCode: NotRequired[str]
    ErrorMessage: NotRequired[str]


class CatalogEntryTypeDef(TypedDict):
    DatabaseName: str
    TableName: str


class CatalogImportStatusTypeDef(TypedDict):
    ImportCompleted: NotRequired[bool]
    ImportTime: NotRequired[datetime]
    ImportedBy: NotRequired[str]


class TargetRedshiftCatalogTypeDef(TypedDict):
    CatalogArn: str


class KafkaStreamingSourceOptionsOutputTypeDef(TypedDict):
    BootstrapServers: NotRequired[str]
    SecurityProtocol: NotRequired[str]
    ConnectionName: NotRequired[str]
    TopicName: NotRequired[str]
    Assign: NotRequired[str]
    SubscribePattern: NotRequired[str]
    Classification: NotRequired[str]
    Delimiter: NotRequired[str]
    StartingOffsets: NotRequired[str]
    EndingOffsets: NotRequired[str]
    PollTimeoutMs: NotRequired[int]
    NumRetries: NotRequired[int]
    RetryIntervalMs: NotRequired[int]
    MaxOffsetsPerTrigger: NotRequired[int]
    MinPartitions: NotRequired[int]
    IncludeHeaders: NotRequired[bool]
    AddRecordTimestamp: NotRequired[str]
    EmitConsumerLagMetrics: NotRequired[str]
    StartingTimestamp: NotRequired[datetime]


class StreamingDataPreviewOptionsTypeDef(TypedDict):
    PollingTime: NotRequired[int]
    RecordPollingLimit: NotRequired[int]


class KinesisStreamingSourceOptionsOutputTypeDef(TypedDict):
    EndpointUrl: NotRequired[str]
    StreamName: NotRequired[str]
    Classification: NotRequired[str]
    Delimiter: NotRequired[str]
    StartingPosition: NotRequired[StartingPositionType]
    MaxFetchTimeInMs: NotRequired[int]
    MaxFetchRecordsPerShard: NotRequired[int]
    MaxRecordPerRead: NotRequired[int]
    AddIdleTimeBetweenReads: NotRequired[bool]
    IdleTimeBetweenReadsInMs: NotRequired[int]
    DescribeShardInterval: NotRequired[int]
    NumRetries: NotRequired[int]
    RetryIntervalMs: NotRequired[int]
    MaxRetryIntervalMs: NotRequired[int]
    AvoidEmptyBatches: NotRequired[bool]
    StreamArn: NotRequired[str]
    RoleArn: NotRequired[str]
    RoleSessionName: NotRequired[str]
    AddRecordTimestamp: NotRequired[str]
    EmitConsumerLagMetrics: NotRequired[str]
    StartingTimestamp: NotRequired[datetime]
    FanoutConsumerARN: NotRequired[str]


class DataLakeAccessPropertiesOutputTypeDef(TypedDict):
    DataLakeAccess: NotRequired[bool]
    DataTransferRole: NotRequired[str]
    KmsKey: NotRequired[str]
    ManagedWorkgroupName: NotRequired[str]
    ManagedWorkgroupStatus: NotRequired[str]
    RedshiftDatabaseName: NotRequired[str]
    StatusMessage: NotRequired[str]
    CatalogType: NotRequired[str]


class IcebergOptimizationPropertiesOutputTypeDef(TypedDict):
    RoleArn: NotRequired[str]
    Compaction: NotRequired[dict[str, str]]
    Retention: NotRequired[dict[str, str]]
    OrphanFileDeletion: NotRequired[dict[str, str]]
    LastUpdatedTime: NotRequired[datetime]


class DataLakeAccessPropertiesTypeDef(TypedDict):
    DataLakeAccess: NotRequired[bool]
    DataTransferRole: NotRequired[str]
    KmsKey: NotRequired[str]
    CatalogType: NotRequired[str]


class IcebergOptimizationPropertiesTypeDef(TypedDict):
    RoleArn: NotRequired[str]
    Compaction: NotRequired[Mapping[str, str]]
    Retention: NotRequired[Mapping[str, str]]
    OrphanFileDeletion: NotRequired[Mapping[str, str]]


class CatalogSchemaChangePolicyTypeDef(TypedDict):
    EnableUpdateCatalog: NotRequired[bool]
    UpdateBehavior: NotRequired[UpdateCatalogBehaviorType]


class CatalogTableConfigOptionsTypeDef(TypedDict):
    DatabaseName: NotRequired[str]
    TableName: NotRequired[str]
    S3Location: NotRequired[str]
    CatalogId: NotRequired[str]


class CatalogTargetOutputTypeDef(TypedDict):
    DatabaseName: str
    Tables: list[str]
    ConnectionName: NotRequired[str]
    EventQueueArn: NotRequired[str]
    DlqEventQueueArn: NotRequired[str]


class CatalogTargetTypeDef(TypedDict):
    DatabaseName: str
    Tables: Sequence[str]
    ConnectionName: NotRequired[str]
    EventQueueArn: NotRequired[str]
    DlqEventQueueArn: NotRequired[str]


class CheckSchemaVersionValidityInputTypeDef(TypedDict):
    DataFormat: DataFormatType
    SchemaDefinition: str


class CsvClassifierTypeDef(TypedDict):
    Name: str
    CreationTime: NotRequired[datetime]
    LastUpdated: NotRequired[datetime]
    Version: NotRequired[int]
    Delimiter: NotRequired[str]
    QuoteSymbol: NotRequired[str]
    ContainsHeader: NotRequired[CsvHeaderOptionType]
    Header: NotRequired[list[str]]
    DisableValueTrimming: NotRequired[bool]
    AllowSingleColumn: NotRequired[bool]
    CustomDatatypeConfigured: NotRequired[bool]
    CustomDatatypes: NotRequired[list[str]]
    Serde: NotRequired[CsvSerdeOptionType]


class GrokClassifierTypeDef(TypedDict):
    Name: str
    Classification: str
    GrokPattern: str
    CreationTime: NotRequired[datetime]
    LastUpdated: NotRequired[datetime]
    Version: NotRequired[int]
    CustomPatterns: NotRequired[str]


class JsonClassifierTypeDef(TypedDict):
    Name: str
    JsonPath: str
    CreationTime: NotRequired[datetime]
    LastUpdated: NotRequired[datetime]
    Version: NotRequired[int]


class XMLClassifierTypeDef(TypedDict):
    Name: str
    Classification: str
    CreationTime: NotRequired[datetime]
    LastUpdated: NotRequired[datetime]
    Version: NotRequired[int]
    RowTag: NotRequired[str]


ConnectorPropertyTypeDef = TypedDict(
    "ConnectorPropertyTypeDef",
    {
        "Name": str,
        "Required": bool,
        "PropertyType": PropertyTypeType,
        "KeyOverride": NotRequired[str],
        "DefaultValue": NotRequired[str],
        "AllowedValues": NotRequired[Sequence[str]],
        "PropertyLocation": NotRequired[PropertyLocationType],
        "Format": NotRequired[str],
    },
)


class CloudWatchEncryptionTypeDef(TypedDict):
    CloudWatchEncryptionMode: NotRequired[CloudWatchEncryptionModeType]
    KmsKeyArn: NotRequired[str]


class ConnectorDataTargetOutputTypeDef(TypedDict):
    Name: str
    ConnectionType: str
    Data: dict[str, str]
    Inputs: NotRequired[list[str]]


class DropDuplicatesOutputTypeDef(TypedDict):
    Name: str
    Inputs: list[str]
    Columns: NotRequired[list[list[str]]]


class DropFieldsOutputTypeDef(TypedDict):
    Name: str
    Inputs: list[str]
    Paths: list[list[str]]


class FillMissingValuesOutputTypeDef(TypedDict):
    Name: str
    Inputs: list[str]
    ImputedPath: str
    FilledPath: NotRequired[str]


class MergeOutputTypeDef(TypedDict):
    Name: str
    Inputs: list[str]
    Source: str
    PrimaryKeys: list[list[str]]


class MicrosoftSQLServerCatalogSourceTypeDef(TypedDict):
    Name: str
    Database: str
    Table: str


class MicrosoftSQLServerCatalogTargetOutputTypeDef(TypedDict):
    Name: str
    Inputs: list[str]
    Database: str
    Table: str


class MySQLCatalogSourceTypeDef(TypedDict):
    Name: str
    Database: str
    Table: str


class MySQLCatalogTargetOutputTypeDef(TypedDict):
    Name: str
    Inputs: list[str]
    Database: str
    Table: str


class OracleSQLCatalogSourceTypeDef(TypedDict):
    Name: str
    Database: str
    Table: str


class OracleSQLCatalogTargetOutputTypeDef(TypedDict):
    Name: str
    Inputs: list[str]
    Database: str
    Table: str


class PIIDetectionOutputTypeDef(TypedDict):
    Name: str
    Inputs: list[str]
    PiiType: PiiTypeType
    EntityTypesToDetect: list[str]
    OutputColumnName: NotRequired[str]
    SampleFraction: NotRequired[float]
    ThresholdFraction: NotRequired[float]
    MaskValue: NotRequired[str]
    RedactText: NotRequired[str]
    RedactChar: NotRequired[str]
    MatchPattern: NotRequired[str]
    NumLeftCharsToExclude: NotRequired[int]
    NumRightCharsToExclude: NotRequired[int]
    DetectionParameters: NotRequired[str]
    DetectionSensitivity: NotRequired[str]


class PostgreSQLCatalogSourceTypeDef(TypedDict):
    Name: str
    Database: str
    Table: str


class PostgreSQLCatalogTargetOutputTypeDef(TypedDict):
    Name: str
    Inputs: list[str]
    Database: str
    Table: str


class RedshiftSourceTypeDef(TypedDict):
    Name: str
    Database: str
    Table: str
    RedshiftTmpDir: NotRequired[str]
    TmpDirIAMRole: NotRequired[str]


class RelationalCatalogSourceTypeDef(TypedDict):
    Name: str
    Database: str
    Table: str


class RenameFieldOutputTypeDef(TypedDict):
    Name: str
    Inputs: list[str]
    SourcePath: list[str]
    TargetPath: list[str]


class SelectFieldsOutputTypeDef(TypedDict):
    Name: str
    Inputs: list[str]
    Paths: list[list[str]]


class SelectFromCollectionOutputTypeDef(TypedDict):
    Name: str
    Inputs: list[str]
    Index: int


class SpigotOutputTypeDef(TypedDict):
    Name: str
    Inputs: list[str]
    Path: str
    Topk: NotRequired[int]
    Prob: NotRequired[float]


class SplitFieldsOutputTypeDef(TypedDict):
    Name: str
    Inputs: list[str]
    Paths: list[list[str]]


class UnionOutputTypeDef(TypedDict):
    Name: str
    Inputs: list[str]
    UnionType: UnionTypeType


class CodeGenEdgeTypeDef(TypedDict):
    Source: str
    Target: str
    TargetParameter: NotRequired[str]


class CodeGenNodeArgTypeDef(TypedDict):
    Name: str
    Value: str
    Param: NotRequired[bool]


class ColumnImportanceTypeDef(TypedDict):
    ColumnName: NotRequired[str]
    Importance: NotRequired[float]


ColumnOutputTypeDef = TypedDict(
    "ColumnOutputTypeDef",
    {
        "Name": str,
        "Type": NotRequired[str],
        "Comment": NotRequired[str],
        "Parameters": NotRequired[dict[str, str]],
    },
)


class ColumnRowFilterTypeDef(TypedDict):
    ColumnName: NotRequired[str]
    RowFilterExpression: NotRequired[str]


class DateColumnStatisticsDataOutputTypeDef(TypedDict):
    NumberOfNulls: int
    NumberOfDistinctValues: int
    MinimumValue: NotRequired[datetime]
    MaximumValue: NotRequired[datetime]


class DoubleColumnStatisticsDataTypeDef(TypedDict):
    NumberOfNulls: int
    NumberOfDistinctValues: int
    MinimumValue: NotRequired[float]
    MaximumValue: NotRequired[float]


class LongColumnStatisticsDataTypeDef(TypedDict):
    NumberOfNulls: int
    NumberOfDistinctValues: int
    MinimumValue: NotRequired[int]
    MaximumValue: NotRequired[int]


class StringColumnStatisticsDataTypeDef(TypedDict):
    MaximumLength: int
    AverageLength: float
    NumberOfNulls: int
    NumberOfDistinctValues: int


class ColumnStatisticsTaskRunTypeDef(TypedDict):
    CustomerId: NotRequired[str]
    ColumnStatisticsTaskRunId: NotRequired[str]
    DatabaseName: NotRequired[str]
    TableName: NotRequired[str]
    ColumnNameList: NotRequired[list[str]]
    CatalogID: NotRequired[str]
    Role: NotRequired[str]
    SampleSize: NotRequired[float]
    SecurityConfiguration: NotRequired[str]
    NumberOfWorkers: NotRequired[int]
    WorkerType: NotRequired[str]
    ComputationType: NotRequired[ComputationTypeType]
    Status: NotRequired[ColumnStatisticsStateType]
    CreationTime: NotRequired[datetime]
    LastUpdated: NotRequired[datetime]
    StartTime: NotRequired[datetime]
    EndTime: NotRequired[datetime]
    ErrorMessage: NotRequired[str]
    DPUSeconds: NotRequired[float]


class ExecutionAttemptTypeDef(TypedDict):
    Status: NotRequired[ExecutionStatusType]
    ColumnStatisticsTaskRunId: NotRequired[str]
    ExecutionTimestamp: NotRequired[datetime]
    ErrorMessage: NotRequired[str]


class ScheduleTypeDef(TypedDict):
    ScheduleExpression: NotRequired[str]
    State: NotRequired[ScheduleStateType]


TimestampTypeDef = Union[datetime, str]
ColumnTypeDef = TypedDict(
    "ColumnTypeDef",
    {
        "Name": str,
        "Type": NotRequired[str],
        "Comment": NotRequired[str],
        "Parameters": NotRequired[Mapping[str, str]],
    },
)


class IcebergCompactionConfigurationTypeDef(TypedDict):
    strategy: NotRequired[CompactionStrategyType]
    minInputFiles: NotRequired[int]
    deleteFileThreshold: NotRequired[int]


class IcebergCompactionMetricsTypeDef(TypedDict):
    NumberOfBytesCompacted: NotRequired[int]
    NumberOfFilesCompacted: NotRequired[int]
    DpuHours: NotRequired[float]
    NumberOfDpus: NotRequired[int]
    JobDurationInHour: NotRequired[float]


class ConditionExpressionTypeDef(TypedDict):
    Condition: str
    TargetColumn: str
    Value: NotRequired[str]


class ConditionTypeDef(TypedDict):
    LogicalOperator: NotRequired[Literal["EQUALS"]]
    JobName: NotRequired[str]
    State: NotRequired[JobRunStateType]
    CrawlerName: NotRequired[str]
    CrawlState: NotRequired[CrawlStateType]


class ConfigurationObjectOutputTypeDef(TypedDict):
    DefaultValue: NotRequired[str]
    AllowedValues: NotRequired[list[str]]
    MinValue: NotRequired[str]
    MaxValue: NotRequired[str]


class ConfigurationObjectTypeDef(TypedDict):
    DefaultValue: NotRequired[str]
    AllowedValues: NotRequired[Sequence[str]]
    MinValue: NotRequired[str]
    MaxValue: NotRequired[str]


class ConfusionMatrixTypeDef(TypedDict):
    NumTruePositives: NotRequired[int]
    NumFalsePositives: NotRequired[int]
    NumTrueNegatives: NotRequired[int]
    NumFalseNegatives: NotRequired[int]


class ConnectionPasswordEncryptionTypeDef(TypedDict):
    ReturnConnectionPasswordEncrypted: bool
    AwsKmsKeyId: NotRequired[str]


class ConnectionTypeVariantTypeDef(TypedDict):
    ConnectionTypeVariantName: NotRequired[str]
    DisplayName: NotRequired[str]
    Description: NotRequired[str]
    LogoUrl: NotRequired[str]


class PhysicalConnectionRequirementsOutputTypeDef(TypedDict):
    SubnetId: NotRequired[str]
    SecurityGroupIdList: NotRequired[list[str]]
    AvailabilityZone: NotRequired[str]


class ConnectionsListOutputTypeDef(TypedDict):
    Connections: NotRequired[list[str]]


class ConnectionsListTypeDef(TypedDict):
    Connections: NotRequired[Sequence[str]]


class ConnectorDataTargetTypeDef(TypedDict):
    Name: str
    ConnectionType: str
    Data: Mapping[str, str]
    Inputs: NotRequired[Sequence[str]]


ConnectorPropertyOutputTypeDef = TypedDict(
    "ConnectorPropertyOutputTypeDef",
    {
        "Name": str,
        "Required": bool,
        "PropertyType": PropertyTypeType,
        "KeyOverride": NotRequired[str],
        "DefaultValue": NotRequired[str],
        "AllowedValues": NotRequired[list[str]],
        "PropertyLocation": NotRequired[PropertyLocationType],
        "Format": NotRequired[str],
    },
)


class CrawlTypeDef(TypedDict):
    State: NotRequired[CrawlStateType]
    StartedOn: NotRequired[datetime]
    CompletedOn: NotRequired[datetime]
    ErrorMessage: NotRequired[str]
    LogGroup: NotRequired[str]
    LogStream: NotRequired[str]


class CrawlerHistoryTypeDef(TypedDict):
    CrawlId: NotRequired[str]
    State: NotRequired[CrawlerHistoryStateType]
    StartTime: NotRequired[datetime]
    EndTime: NotRequired[datetime]
    Summary: NotRequired[str]
    ErrorMessage: NotRequired[str]
    LogGroup: NotRequired[str]
    LogStream: NotRequired[str]
    MessagePrefix: NotRequired[str]
    DPUHour: NotRequired[float]


class CrawlerMetricsTypeDef(TypedDict):
    CrawlerName: NotRequired[str]
    TimeLeftSeconds: NotRequired[float]
    StillEstimating: NotRequired[bool]
    LastRuntimeSeconds: NotRequired[float]
    MedianRuntimeSeconds: NotRequired[float]
    TablesCreated: NotRequired[int]
    TablesUpdated: NotRequired[int]
    TablesDeleted: NotRequired[int]
    AssetsCreated: NotRequired[int]
    AssetsUpdated: NotRequired[int]
    AssetsDeleted: NotRequired[int]


class DeltaTargetOutputTypeDef(TypedDict):
    DeltaTables: NotRequired[list[str]]
    ConnectionName: NotRequired[str]
    WriteManifest: NotRequired[bool]
    CreateNativeDeltaTable: NotRequired[bool]


class DynamoDBTargetTypeDef(TypedDict):
    Path: NotRequired[str]
    scanAll: NotRequired[bool]
    scanRate: NotRequired[float]


class HudiTargetOutputTypeDef(TypedDict):
    Paths: NotRequired[list[str]]
    ConnectionName: NotRequired[str]
    Exclusions: NotRequired[list[str]]
    MaximumTraversalDepth: NotRequired[int]


class IcebergTargetOutputTypeDef(TypedDict):
    Paths: NotRequired[list[str]]
    ConnectionName: NotRequired[str]
    Exclusions: NotRequired[list[str]]
    MaximumTraversalDepth: NotRequired[int]


class JdbcTargetOutputTypeDef(TypedDict):
    ConnectionName: NotRequired[str]
    Path: NotRequired[str]
    Exclusions: NotRequired[list[str]]
    EnableAdditionalMetadata: NotRequired[list[JdbcMetadataEntryType]]


class LineageTargetTypeDef(TypedDict):
    ConnectionName: str


class MongoDBTargetTypeDef(TypedDict):
    ConnectionName: NotRequired[str]
    Path: NotRequired[str]
    ScanAll: NotRequired[bool]


class S3TargetOutputTypeDef(TypedDict):
    Path: NotRequired[str]
    Exclusions: NotRequired[list[str]]
    ConnectionName: NotRequired[str]
    SampleSize: NotRequired[int]
    EventQueueArn: NotRequired[str]
    DlqEventQueueArn: NotRequired[str]


class DeltaTargetTypeDef(TypedDict):
    DeltaTables: NotRequired[Sequence[str]]
    ConnectionName: NotRequired[str]
    WriteManifest: NotRequired[bool]
    CreateNativeDeltaTable: NotRequired[bool]


class HudiTargetTypeDef(TypedDict):
    Paths: NotRequired[Sequence[str]]
    ConnectionName: NotRequired[str]
    Exclusions: NotRequired[Sequence[str]]
    MaximumTraversalDepth: NotRequired[int]


class IcebergTargetTypeDef(TypedDict):
    Paths: NotRequired[Sequence[str]]
    ConnectionName: NotRequired[str]
    Exclusions: NotRequired[Sequence[str]]
    MaximumTraversalDepth: NotRequired[int]


class JdbcTargetTypeDef(TypedDict):
    ConnectionName: NotRequired[str]
    Path: NotRequired[str]
    Exclusions: NotRequired[Sequence[str]]
    EnableAdditionalMetadata: NotRequired[Sequence[JdbcMetadataEntryType]]


class S3TargetTypeDef(TypedDict):
    Path: NotRequired[str]
    Exclusions: NotRequired[Sequence[str]]
    ConnectionName: NotRequired[str]
    SampleSize: NotRequired[int]
    EventQueueArn: NotRequired[str]
    DlqEventQueueArn: NotRequired[str]


class LakeFormationConfigurationTypeDef(TypedDict):
    UseLakeFormationCredentials: NotRequired[bool]
    AccountId: NotRequired[str]


class LastCrawlInfoTypeDef(TypedDict):
    Status: NotRequired[LastCrawlStatusType]
    ErrorMessage: NotRequired[str]
    LogGroup: NotRequired[str]
    LogStream: NotRequired[str]
    MessagePrefix: NotRequired[str]
    StartTime: NotRequired[datetime]


class LineageConfigurationTypeDef(TypedDict):
    CrawlerLineageSettings: NotRequired[CrawlerLineageSettingsType]


class RecrawlPolicyTypeDef(TypedDict):
    RecrawlBehavior: NotRequired[RecrawlBehaviorType]


class SchemaChangePolicyTypeDef(TypedDict):
    UpdateBehavior: NotRequired[UpdateBehaviorType]
    DeleteBehavior: NotRequired[DeleteBehaviorType]


class CrawlsFilterTypeDef(TypedDict):
    FieldName: NotRequired[FieldNameType]
    FilterOperator: NotRequired[FilterOperatorType]
    FieldValue: NotRequired[str]


class CreateBlueprintRequestTypeDef(TypedDict):
    Name: str
    BlueprintLocation: str
    Description: NotRequired[str]
    Tags: NotRequired[Mapping[str, str]]


class CreateCsvClassifierRequestTypeDef(TypedDict):
    Name: str
    Delimiter: NotRequired[str]
    QuoteSymbol: NotRequired[str]
    ContainsHeader: NotRequired[CsvHeaderOptionType]
    Header: NotRequired[Sequence[str]]
    DisableValueTrimming: NotRequired[bool]
    AllowSingleColumn: NotRequired[bool]
    CustomDatatypeConfigured: NotRequired[bool]
    CustomDatatypes: NotRequired[Sequence[str]]
    Serde: NotRequired[CsvSerdeOptionType]


class CreateGrokClassifierRequestTypeDef(TypedDict):
    Classification: str
    Name: str
    GrokPattern: str
    CustomPatterns: NotRequired[str]


class CreateJsonClassifierRequestTypeDef(TypedDict):
    Name: str
    JsonPath: str


class CreateXMLClassifierRequestTypeDef(TypedDict):
    Classification: str
    Name: str
    RowTag: NotRequired[str]


class CreateColumnStatisticsTaskSettingsRequestTypeDef(TypedDict):
    DatabaseName: str
    TableName: str
    Role: str
    Schedule: NotRequired[str]
    ColumnNameList: NotRequired[Sequence[str]]
    SampleSize: NotRequired[float]
    CatalogID: NotRequired[str]
    SecurityConfiguration: NotRequired[str]
    Tags: NotRequired[Mapping[str, str]]


class CreateCustomEntityTypeRequestTypeDef(TypedDict):
    Name: str
    RegexString: str
    ContextWords: NotRequired[Sequence[str]]
    Tags: NotRequired[Mapping[str, str]]


class DataQualityTargetTableTypeDef(TypedDict):
    TableName: str
    DatabaseName: str
    CatalogId: NotRequired[str]


class CreateDevEndpointRequestTypeDef(TypedDict):
    EndpointName: str
    RoleArn: str
    SecurityGroupIds: NotRequired[Sequence[str]]
    SubnetId: NotRequired[str]
    PublicKey: NotRequired[str]
    PublicKeys: NotRequired[Sequence[str]]
    NumberOfNodes: NotRequired[int]
    WorkerType: NotRequired[WorkerTypeType]
    GlueVersion: NotRequired[str]
    NumberOfWorkers: NotRequired[int]
    ExtraPythonLibsS3Path: NotRequired[str]
    ExtraJarsS3Path: NotRequired[str]
    SecurityConfiguration: NotRequired[str]
    Tags: NotRequired[Mapping[str, str]]
    Arguments: NotRequired[Mapping[str, str]]


class CreateGlossaryRequestTypeDef(TypedDict):
    Name: str
    Description: NotRequired[str]
    ClientToken: NotRequired[str]


class CreateGlossaryTermRequestTypeDef(TypedDict):
    GlossaryIdentifier: str
    Name: str
    ShortDescription: NotRequired[str]
    LongDescription: NotRequired[str]
    ClientToken: NotRequired[str]


class CreateGlueIdentityCenterConfigurationRequestTypeDef(TypedDict):
    InstanceArn: str
    Scopes: NotRequired[Sequence[str]]
    UserBackgroundSessionsEnabled: NotRequired[bool]


class TagTypeDef(TypedDict):
    key: NotRequired[str]
    value: NotRequired[str]


class SourceProcessingPropertiesTypeDef(TypedDict):
    RoleArn: NotRequired[str]


class TargetProcessingPropertiesTypeDef(TypedDict):
    RoleArn: NotRequired[str]
    KmsArn: NotRequired[str]
    ConnectionName: NotRequired[str]
    EventBusArn: NotRequired[str]


class IntegrationConfigOutputTypeDef(TypedDict):
    RefreshInterval: NotRequired[str]
    SourceProperties: NotRequired[dict[str, str]]
    ContinuousSync: NotRequired[bool]
    TargetNamespace: NotRequired[str]


class IntegrationErrorTypeDef(TypedDict):
    ErrorCode: NotRequired[str]
    ErrorMessage: NotRequired[str]


class ExecutionPropertyTypeDef(TypedDict):
    MaxConcurrentRuns: NotRequired[int]


class JobCommandTypeDef(TypedDict):
    Name: NotRequired[str]
    ScriptLocation: NotRequired[str]
    PythonVersion: NotRequired[str]
    Runtime: NotRequired[str]


class SourceControlDetailsTypeDef(TypedDict):
    Provider: NotRequired[SourceControlProviderType]
    Repository: NotRequired[str]
    Owner: NotRequired[str]
    Branch: NotRequired[str]
    Folder: NotRequired[str]
    LastCommitId: NotRequired[str]
    AuthStrategy: NotRequired[SourceControlAuthStrategyType]
    AuthToken: NotRequired[str]


class PartitionIndexTypeDef(TypedDict):
    Keys: Sequence[str]
    IndexName: str


class CreateRegistryInputTypeDef(TypedDict):
    RegistryName: str
    Description: NotRequired[str]
    Tags: NotRequired[Mapping[str, str]]


class RegistryIdTypeDef(TypedDict):
    RegistryName: NotRequired[str]
    RegistryArn: NotRequired[str]


class SessionCommandTypeDef(TypedDict):
    Name: NotRequired[str]
    PythonVersion: NotRequired[str]


class EventBatchingConditionTypeDef(TypedDict):
    BatchSize: int
    BatchWindow: NotRequired[int]


class CreateWorkflowRequestTypeDef(TypedDict):
    Name: str
    Description: NotRequired[str]
    DefaultRunProperties: NotRequired[Mapping[str, str]]
    Tags: NotRequired[Mapping[str, str]]
    MaxConcurrentRuns: NotRequired[int]


class CredentialBrokerPropertiesTypeDef(TypedDict):
    CredentialProviderArn: NotRequired[str]
    OAuth2GrantType: NotRequired[OAuth2GrantTypeType]
    Scopes: NotRequired[Sequence[str]]


class DDBELTCatalogAdditionalOptionsTypeDef(TypedDict):
    DynamodbExport: NotRequired[str]
    DynamodbUnnestDDBJson: NotRequired[bool]


class DDBELTConnectionOptionsTypeDef(TypedDict):
    DynamodbTableArn: str
    DynamodbExport: NotRequired[DdbExportTypeType]
    DynamodbUnnestDDBJson: NotRequired[bool]
    DynamodbS3Bucket: NotRequired[str]
    DynamodbS3Prefix: NotRequired[str]
    DynamodbS3BucketOwner: NotRequired[str]
    DynamodbStsRoleArn: NotRequired[str]


class DQResultsPublishingOptionsTypeDef(TypedDict):
    EvaluationContext: NotRequired[str]
    ResultsS3Prefix: NotRequired[str]
    CloudWatchMetricsEnabled: NotRequired[bool]
    ResultsPublishingEnabled: NotRequired[bool]


class DQStopJobOnFailureOptionsTypeDef(TypedDict):
    StopJobOnFailureTiming: NotRequired[DQStopJobOnFailureTimingType]


class EncryptionAtRestTypeDef(TypedDict):
    CatalogEncryptionMode: CatalogEncryptionModeType
    SseAwsKmsKeyId: NotRequired[str]
    CatalogEncryptionServiceRole: NotRequired[str]


class DataLakePrincipalTypeDef(TypedDict):
    DataLakePrincipalIdentifier: NotRequired[str]


class DataQualityAggregatedMetricsTypeDef(TypedDict):
    TotalRowsProcessed: NotRequired[float]
    TotalRowsPassed: NotRequired[float]
    TotalRowsFailed: NotRequired[float]
    TotalRulesProcessed: NotRequired[float]
    TotalRulesPassed: NotRequired[float]
    TotalRulesFailed: NotRequired[float]


class DistributionDataOutputTypeDef(TypedDict):
    BinEdges: NotRequired[list[str]]
    Count: NotRequired[list[int]]
    DataType: NotRequired[str]
    NullCount: NotRequired[int]
    TailCount: NotRequired[int]


class DataQualityConfigurationV2TypeDef(TypedDict):
    ObservationsEnabled: NotRequired[ObservationConfigurationType]
    ObservationMode: NotRequired[ObservationModeType]


class DataQualityEncryptionTypeDef(TypedDict):
    DataQualityEncryptionMode: NotRequired[DataQualityEncryptionModeType]
    KmsKeyArn: NotRequired[str]


class DataQualityEvaluationConfigGlueTablesOutputTypeDef(TypedDict):
    CatalogId: str
    DatabaseName: NotRequired[str]
    TableNamePattern: NotRequired[str]
    PreProcessingQuery: NotRequired[str]
    ConnectionName: NotRequired[str]
    AdditionalOptions: NotRequired[dict[str, str]]


class DataQualityEvaluationConfigGlueTablesTypeDef(TypedDict):
    CatalogId: str
    DatabaseName: NotRequired[str]
    TableNamePattern: NotRequired[str]
    PreProcessingQuery: NotRequired[str]
    ConnectionName: NotRequired[str]
    AdditionalOptions: NotRequired[Mapping[str, str]]


class DataQualityEvaluationConfigListGlueTablesTypeDef(TypedDict):
    CatalogId: str
    DatabaseName: NotRequired[str]
    TableNamePattern: NotRequired[str]


class DataQualityExportTypeDef(TypedDict):
    S3TablesExport: NotRequired[ExportSettingType]


class DataQualityGlueTableOutputTypeDef(TypedDict):
    DatabaseName: str
    TableName: str
    CatalogId: NotRequired[str]
    ConnectionName: NotRequired[str]
    AdditionalOptions: NotRequired[dict[str, str]]
    PreProcessingQuery: NotRequired[str]


class DataQualityGlueTableTypeDef(TypedDict):
    DatabaseName: str
    TableName: str
    CatalogId: NotRequired[str]
    ConnectionName: NotRequired[str]
    AdditionalOptions: NotRequired[Mapping[str, str]]
    PreProcessingQuery: NotRequired[str]


class DataQualityMetricValuesTypeDef(TypedDict):
    ActualValue: NotRequired[float]
    ExpectedValue: NotRequired[float]
    LowerLimit: NotRequired[float]
    UpperLimit: NotRequired[float]


class DataQualityRuleResultOutputTypeDef(TypedDict):
    Name: NotRequired[str]
    Description: NotRequired[str]
    EvaluationMessage: NotRequired[str]
    Result: NotRequired[DataQualityRuleResultStatusType]
    EvaluatedMetrics: NotRequired[dict[str, float]]
    EvaluatedRule: NotRequired[str]
    RuleMetrics: NotRequired[dict[str, float]]
    Labels: NotRequired[dict[str, str]]


class DataQualityRuleRecommendationRunAdditionalRunOptionsTypeDef(TypedDict):
    CustomLogGroupPrefix: NotRequired[str]


class DataQualityRuleResultTypeDef(TypedDict):
    Name: NotRequired[str]
    Description: NotRequired[str]
    EvaluationMessage: NotRequired[str]
    Result: NotRequired[DataQualityRuleResultStatusType]
    EvaluatedMetrics: NotRequired[Mapping[str, float]]
    EvaluatedRule: NotRequired[str]
    RuleMetrics: NotRequired[Mapping[str, float]]
    Labels: NotRequired[Mapping[str, str]]


class DataQualityTelemetryTypeDef(TypedDict):
    VcpuHours: NotRequired[float]
    FlagsEnabled: NotRequired[Mapping[str, str]]
    LibraryVersion: NotRequired[str]
    SparkVersion: NotRequired[str]
    HostRuntimeVersion: NotRequired[str]
    Engine: NotRequired[DataQualityEngineType]


class GlueTableOutputTypeDef(TypedDict):
    DatabaseName: str
    TableName: str
    CatalogId: NotRequired[str]
    ConnectionName: NotRequired[str]
    AdditionalOptions: NotRequired[dict[str, str]]


class DatabaseIdentifierTypeDef(TypedDict):
    CatalogId: NotRequired[str]
    DatabaseName: NotRequired[str]
    Region: NotRequired[str]


class FederatedDatabaseTypeDef(TypedDict):
    Identifier: NotRequired[str]
    ConnectionName: NotRequired[str]
    ConnectionType: NotRequired[str]


class DatatypeTypeDef(TypedDict):
    Id: str
    Label: str


class DecimalNumberOutputTypeDef(TypedDict):
    UnscaledValue: bytes
    Scale: int


class DeleteAssetRequestTypeDef(TypedDict):
    Identifier: str


class DeleteAttachmentRequestTypeDef(TypedDict):
    AssetIdentifier: str
    AttachmentName: str
    IterableFormName: NotRequired[str]
    ItemIdentifier: NotRequired[str]


class DeleteBlueprintRequestTypeDef(TypedDict):
    Name: str


class DeleteCatalogRequestTypeDef(TypedDict):
    CatalogId: str


class DeleteClassifierRequestTypeDef(TypedDict):
    Name: str


class DeleteColumnStatisticsForPartitionRequestTypeDef(TypedDict):
    DatabaseName: str
    TableName: str
    PartitionValues: Sequence[str]
    ColumnName: str
    CatalogId: NotRequired[str]


class DeleteColumnStatisticsForTableRequestTypeDef(TypedDict):
    DatabaseName: str
    TableName: str
    ColumnName: str
    CatalogId: NotRequired[str]


class DeleteColumnStatisticsTaskSettingsRequestTypeDef(TypedDict):
    DatabaseName: str
    TableName: str
    CatalogID: NotRequired[str]


class DeleteConnectionRequestTypeDef(TypedDict):
    ConnectionName: str
    CatalogId: NotRequired[str]


class DeleteConnectionTypeRequestTypeDef(TypedDict):
    ConnectionType: str


class DeleteCrawlerRequestTypeDef(TypedDict):
    Name: str


class DeleteCustomEntityTypeRequestTypeDef(TypedDict):
    Name: str


class DeleteDataQualityEvaluationConfigRequestTypeDef(TypedDict):
    Name: str


class DeleteDataQualityRulesetRequestTypeDef(TypedDict):
    Name: str


class DeleteDatabaseRequestTypeDef(TypedDict):
    Name: str
    CatalogId: NotRequired[str]


class DeleteDevEndpointRequestTypeDef(TypedDict):
    EndpointName: str


class DeleteFormTypeRequestTypeDef(TypedDict):
    Identifier: str


class DeleteGlossaryRequestTypeDef(TypedDict):
    Identifier: str


class DeleteGlossaryTermRequestTypeDef(TypedDict):
    Identifier: str


class DeleteIntegrationRequestTypeDef(TypedDict):
    IntegrationIdentifier: str


class DeleteIntegrationResourcePropertyRequestTypeDef(TypedDict):
    ResourceArn: str


class DeleteIntegrationTablePropertiesRequestTypeDef(TypedDict):
    ResourceArn: str
    TableName: str


class DeleteJobRequestTypeDef(TypedDict):
    JobName: str


class DeleteMLTransformRequestTypeDef(TypedDict):
    TransformId: str


class DeletePartitionIndexRequestTypeDef(TypedDict):
    DatabaseName: str
    TableName: str
    IndexName: str
    CatalogId: NotRequired[str]


class DeletePartitionRequestTypeDef(TypedDict):
    DatabaseName: str
    TableName: str
    PartitionValues: Sequence[str]
    CatalogId: NotRequired[str]


class DeleteResourcePolicyRequestTypeDef(TypedDict):
    PolicyHashCondition: NotRequired[str]
    ResourceArn: NotRequired[str]


class SchemaIdTypeDef(TypedDict):
    SchemaArn: NotRequired[str]
    SchemaName: NotRequired[str]
    RegistryName: NotRequired[str]


class DeleteSecurityConfigurationRequestTypeDef(TypedDict):
    Name: str


class DeleteSessionRequestTypeDef(TypedDict):
    Id: str
    RequestOrigin: NotRequired[str]


DeleteTableOptimizerRequestTypeDef = TypedDict(
    "DeleteTableOptimizerRequestTypeDef",
    {
        "CatalogId": str,
        "DatabaseName": str,
        "TableName": str,
        "Type": TableOptimizerTypeType,
    },
)


class DeleteTableRequestTypeDef(TypedDict):
    DatabaseName: str
    Name: str
    CatalogId: NotRequired[str]
    TransactionId: NotRequired[str]


class DeleteTableVersionRequestTypeDef(TypedDict):
    DatabaseName: str
    TableName: str
    VersionId: str
    CatalogId: NotRequired[str]


class DeleteTriggerRequestTypeDef(TypedDict):
    Name: str


class DeleteUsageProfileRequestTypeDef(TypedDict):
    Name: str


class DeleteUserDefinedFunctionRequestTypeDef(TypedDict):
    DatabaseName: str
    FunctionName: str
    CatalogId: NotRequired[str]


class DeleteWorkflowRequestTypeDef(TypedDict):
    Name: str


class DescribeConnectionTypeRequestTypeDef(TypedDict):
    ConnectionType: str


class PaginatorConfigTypeDef(TypedDict):
    MaxItems: NotRequired[int]
    PageSize: NotRequired[int]
    StartingToken: NotRequired[str]


class DescribeEntityRequestTypeDef(TypedDict):
    ConnectionName: str
    EntityName: str
    CatalogId: NotRequired[str]
    NextToken: NotRequired[str]
    DataStoreApiVersion: NotRequired[str]


class FieldTypeDef(TypedDict):
    FieldName: NotRequired[str]
    Label: NotRequired[str]
    Description: NotRequired[str]
    FieldType: NotRequired[FieldDataTypeType]
    IsPrimaryKey: NotRequired[bool]
    IsNullable: NotRequired[bool]
    IsRetrievable: NotRequired[bool]
    IsFilterable: NotRequired[bool]
    IsPartitionable: NotRequired[bool]
    IsCreateable: NotRequired[bool]
    IsUpdateable: NotRequired[bool]
    IsUpsertable: NotRequired[bool]
    IsDefaultOnCreate: NotRequired[bool]
    SupportedValues: NotRequired[list[str]]
    SupportedFilterOperators: NotRequired[list[FieldFilterOperatorType]]
    ParentField: NotRequired[str]
    NativeDataType: NotRequired[str]
    CustomProperties: NotRequired[dict[str, str]]


class DescribeInboundIntegrationsRequestTypeDef(TypedDict):
    IntegrationArn: NotRequired[str]
    Marker: NotRequired[str]
    MaxRecords: NotRequired[int]
    TargetArn: NotRequired[str]


class IntegrationFilterTypeDef(TypedDict):
    Name: NotRequired[str]
    Values: NotRequired[Sequence[str]]


class DevEndpointCustomLibrariesTypeDef(TypedDict):
    ExtraPythonLibsS3Path: NotRequired[str]
    ExtraJarsS3Path: NotRequired[str]


class DirectSchemaChangePolicyTypeDef(TypedDict):
    EnableUpdateCatalog: NotRequired[bool]
    UpdateBehavior: NotRequired[UpdateCatalogBehaviorType]
    Table: NotRequired[str]
    Database: NotRequired[str]


class DisassociateGlossaryTermsRequestTypeDef(TypedDict):
    AssetIdentifier: str
    GlossaryTermIdentifiers: Sequence[str]
    IterableFormName: NotRequired[str]
    ItemIdentifier: NotRequired[str]
    ClientToken: NotRequired[str]


class DistributionDataTypeDef(TypedDict):
    BinEdges: NotRequired[Sequence[str]]
    Count: NotRequired[Sequence[int]]
    DataType: NotRequired[str]
    NullCount: NotRequired[int]
    TailCount: NotRequired[int]


class DropDuplicatesTypeDef(TypedDict):
    Name: str
    Inputs: Sequence[str]
    Columns: NotRequired[Sequence[Sequence[str]]]


class DropFieldsTypeDef(TypedDict):
    Name: str
    Inputs: Sequence[str]
    Paths: Sequence[Sequence[str]]


class NullCheckBoxListTypeDef(TypedDict):
    IsEmpty: NotRequired[bool]
    IsNullString: NotRequired[bool]
    IsNegOne: NotRequired[bool]


TransformConfigParameterOutputTypeDef = TypedDict(
    "TransformConfigParameterOutputTypeDef",
    {
        "Name": str,
        "Type": ParamTypeType,
        "ValidationRule": NotRequired[str],
        "ValidationMessage": NotRequired[str],
        "Value": NotRequired[list[str]],
        "ListType": NotRequired[ParamTypeType],
        "IsOptional": NotRequired[bool],
    },
)


class EdgeTypeDef(TypedDict):
    SourceId: NotRequired[str]
    DestinationId: NotRequired[str]


class JobBookmarksEncryptionTypeDef(TypedDict):
    JobBookmarksEncryptionMode: NotRequired[JobBookmarksEncryptionModeType]
    KmsKeyArn: NotRequired[str]


class S3EncryptionTypeDef(TypedDict):
    S3EncryptionMode: NotRequired[S3EncryptionModeType]
    KmsKeyArn: NotRequired[str]


class EntityTypeDef(TypedDict):
    EntityName: NotRequired[str]
    Label: NotRequired[str]
    IsParentEntity: NotRequired[bool]
    Description: NotRequired[str]
    Category: NotRequired[str]
    CustomProperties: NotRequired[dict[str, str]]


class ErrorDetailsTypeDef(TypedDict):
    ErrorCode: NotRequired[str]
    ErrorMessage: NotRequired[str]


class ExportEncryptionConfigurationTypeDef(TypedDict):
    SseAlgorithm: NotRequired[str]
    KmsKeyArn: NotRequired[str]


class ExportLabelsTaskRunPropertiesTypeDef(TypedDict):
    OutputS3Path: NotRequired[str]


class ResponseExtractionMappingTypeDef(TypedDict):
    ContentPath: NotRequired[str]
    HeaderKey: NotRequired[str]


class FederatedTableTypeDef(TypedDict):
    Identifier: NotRequired[str]
    DatabaseIdentifier: NotRequired[str]
    ConnectionName: NotRequired[str]
    ConnectionType: NotRequired[str]


class FillMissingValuesTypeDef(TypedDict):
    Name: str
    Inputs: Sequence[str]
    ImputedPath: str
    FilledPath: NotRequired[str]


class FilterStringConfigurationTypeDef(TypedDict):
    QueryParameterName: str
    QuoteStringValues: NotRequired[bool]
    QuoteCharacter: NotRequired[str]


FilterValueOutputTypeDef = TypedDict(
    "FilterValueOutputTypeDef",
    {
        "Type": FilterValueTypeType,
        "Value": list[str],
    },
)
FilterValueTypeDef = TypedDict(
    "FilterValueTypeDef",
    {
        "Type": FilterValueTypeType,
        "Value": Sequence[str],
    },
)


class FindMatchesParametersTypeDef(TypedDict):
    PrimaryKeyColumnName: NotRequired[str]
    PrecisionRecallTradeoff: NotRequired[float]
    AccuracyCostTradeoff: NotRequired[float]
    EnforceProvidedLabels: NotRequired[bool]


class FindMatchesTaskRunPropertiesTypeDef(TypedDict):
    JobId: NotRequired[str]
    JobName: NotRequired[str]
    JobRunId: NotRequired[str]


class FormTypeItemTypeDef(TypedDict):
    Id: NotRequired[str]
    Name: NotRequired[str]
    UpdatedAt: NotRequired[datetime]


class GetAssetInputTypeDef(TypedDict):
    Identifier: str


class IterableFormEntryTypeDef(TypedDict):
    FormTypeId: NotRequired[str]


class GetAssetTypeRequestTypeDef(TypedDict):
    Identifier: str


class GetBlueprintRequestTypeDef(TypedDict):
    Name: str
    IncludeBlueprint: NotRequired[bool]
    IncludeParameterSpec: NotRequired[bool]


class GetBlueprintRunRequestTypeDef(TypedDict):
    BlueprintName: str
    RunId: str


class GetBlueprintRunsRequestTypeDef(TypedDict):
    BlueprintName: str
    NextToken: NotRequired[str]
    MaxResults: NotRequired[int]


class GetCatalogImportStatusRequestTypeDef(TypedDict):
    CatalogId: NotRequired[str]


class GetCatalogRequestTypeDef(TypedDict):
    CatalogId: str


class GetCatalogsRequestTypeDef(TypedDict):
    ParentCatalogId: NotRequired[str]
    NextToken: NotRequired[str]
    MaxResults: NotRequired[int]
    Recursive: NotRequired[bool]
    IncludeRoot: NotRequired[bool]
    HasDatabases: NotRequired[bool]


class GetClassifierRequestTypeDef(TypedDict):
    Name: str


class GetClassifiersRequestTypeDef(TypedDict):
    MaxResults: NotRequired[int]
    NextToken: NotRequired[str]


class GetColumnStatisticsForPartitionRequestTypeDef(TypedDict):
    DatabaseName: str
    TableName: str
    PartitionValues: Sequence[str]
    ColumnNames: Sequence[str]
    CatalogId: NotRequired[str]


class GetColumnStatisticsForTableRequestTypeDef(TypedDict):
    DatabaseName: str
    TableName: str
    ColumnNames: Sequence[str]
    CatalogId: NotRequired[str]


class GetColumnStatisticsTaskRunRequestTypeDef(TypedDict):
    ColumnStatisticsTaskRunId: str


class GetColumnStatisticsTaskRunsRequestTypeDef(TypedDict):
    DatabaseName: str
    TableName: str
    MaxResults: NotRequired[int]
    NextToken: NotRequired[str]
    CatalogID: NotRequired[str]


class GetColumnStatisticsTaskSettingsRequestTypeDef(TypedDict):
    DatabaseName: str
    TableName: str
    CatalogID: NotRequired[str]


class GetConnectionRequestTypeDef(TypedDict):
    Name: str
    CatalogId: NotRequired[str]
    HidePassword: NotRequired[bool]
    ApplyOverrideForComputeEnvironment: NotRequired[ComputeEnvironmentType]


class GetConnectionsFilterTypeDef(TypedDict):
    MatchCriteria: NotRequired[Sequence[str]]
    ConnectionType: NotRequired[ConnectionTypeType]
    ConnectionSchemaVersion: NotRequired[int]


class GetCrawlerMetricsRequestTypeDef(TypedDict):
    CrawlerNameList: NotRequired[Sequence[str]]
    MaxResults: NotRequired[int]
    NextToken: NotRequired[str]


class GetCrawlerRequestTypeDef(TypedDict):
    Name: str


class GetCrawlersRequestTypeDef(TypedDict):
    MaxResults: NotRequired[int]
    NextToken: NotRequired[str]


class GetCustomEntityTypeRequestTypeDef(TypedDict):
    Name: str


class GetDashboardUrlRequestTypeDef(TypedDict):
    ResourceId: str
    ResourceType: GlueResourceTypeType
    RequestOrigin: NotRequired[str]


class GetDataCatalogEncryptionSettingsRequestTypeDef(TypedDict):
    CatalogId: NotRequired[str]


class GetDataQualityEvaluationConfigRequestTypeDef(TypedDict):
    Name: str


class GetDataQualityModelRequestTypeDef(TypedDict):
    ProfileId: str
    StatisticId: NotRequired[str]


class GetDataQualityModelResultRequestTypeDef(TypedDict):
    StatisticId: str
    ProfileId: str


class StatisticModelResultTypeDef(TypedDict):
    LowerBound: NotRequired[float]
    UpperBound: NotRequired[float]
    PredictedValue: NotRequired[float]
    ActualValue: NotRequired[float]
    Date: NotRequired[datetime]
    InclusionAnnotation: NotRequired[InclusionAnnotationValueType]


class GetDataQualityResultRequestTypeDef(TypedDict):
    ResultId: str


class GetDataQualityResultV2RequestTypeDef(TypedDict):
    ResultId: str


class GetDataQualityRuleRecommendationRunRequestTypeDef(TypedDict):
    RunId: str


class GetDataQualityRulesetEvaluationRunRequestTypeDef(TypedDict):
    RunId: str


class GetDataQualityRulesetRequestTypeDef(TypedDict):
    Name: str


class GetDatabaseRequestTypeDef(TypedDict):
    Name: str
    CatalogId: NotRequired[str]


class GetDatabasesRequestTypeDef(TypedDict):
    CatalogId: NotRequired[str]
    NextToken: NotRequired[str]
    MaxResults: NotRequired[int]
    ResourceShareType: NotRequired[ResourceShareTypeType]
    AttributesToGet: NotRequired[Sequence[DatabaseAttributesType]]


class GetDataflowGraphRequestTypeDef(TypedDict):
    PythonScript: NotRequired[str]


class GetDevEndpointRequestTypeDef(TypedDict):
    EndpointName: str


class GetDevEndpointsRequestTypeDef(TypedDict):
    MaxResults: NotRequired[int]
    NextToken: NotRequired[str]


class GetEntityRecordsRequestTypeDef(TypedDict):
    EntityName: str
    Limit: int
    ConnectionName: NotRequired[str]
    CatalogId: NotRequired[str]
    NextToken: NotRequired[str]
    DataStoreApiVersion: NotRequired[str]
    ConnectionOptions: NotRequired[Mapping[str, str]]
    FilterPredicate: NotRequired[str]
    OrderBy: NotRequired[str]
    SelectedFields: NotRequired[Sequence[str]]


class GetFormTypeRequestTypeDef(TypedDict):
    Identifier: str


class GetGlossaryRequestTypeDef(TypedDict):
    Identifier: str


class GetGlossaryTermRequestTypeDef(TypedDict):
    Identifier: str


class GetIntegrationResourcePropertyRequestTypeDef(TypedDict):
    ResourceArn: str


class GetIntegrationTablePropertiesRequestTypeDef(TypedDict):
    ResourceArn: str
    TableName: str


class SourceTableConfigOutputTypeDef(TypedDict):
    Fields: NotRequired[list[str]]
    FilterPredicate: NotRequired[str]
    PrimaryKey: NotRequired[list[str]]
    RecordUpdateField: NotRequired[str]


class GetJobBookmarkRequestTypeDef(TypedDict):
    JobName: str
    RunId: NotRequired[str]


class JobBookmarkEntryTypeDef(TypedDict):
    JobName: NotRequired[str]
    Version: NotRequired[int]
    Run: NotRequired[int]
    Attempt: NotRequired[int]
    PreviousRunId: NotRequired[str]
    RunId: NotRequired[str]
    JobBookmark: NotRequired[str]


class GetJobRequestTypeDef(TypedDict):
    JobName: str


class GetJobRunRequestTypeDef(TypedDict):
    JobName: str
    RunId: str
    PredecessorsIncluded: NotRequired[bool]


class GetJobRunsRequestTypeDef(TypedDict):
    JobName: str
    NextToken: NotRequired[str]
    MaxResults: NotRequired[int]


class GetJobUpgradeAnalysisRequestTypeDef(TypedDict):
    analysisId: str
    jobName: str


class GetJobsRequestTypeDef(TypedDict):
    NextToken: NotRequired[str]
    MaxResults: NotRequired[int]


class GetLineageNodeRequestTypeDef(TypedDict):
    Identifier: str


class LineageFormTypeDef(TypedDict):
    TypeName: NotRequired[str]
    Content: NotRequired[str]


class LineageNodeReferenceTypeDef(TypedDict):
    Id: NotRequired[str]


class GetMLTaskRunRequestTypeDef(TypedDict):
    TransformId: str
    TaskRunId: str


class TaskRunSortCriteriaTypeDef(TypedDict):
    Column: TaskRunSortColumnTypeType
    SortDirection: SortDirectionTypeType


class GetMLTransformRequestTypeDef(TypedDict):
    TransformId: str


class SchemaColumnTypeDef(TypedDict):
    Name: NotRequired[str]
    DataType: NotRequired[str]


class TransformSortCriteriaTypeDef(TypedDict):
    Column: TransformSortColumnTypeType
    SortDirection: SortDirectionTypeType


class MappingEntryTypeDef(TypedDict):
    SourceTable: NotRequired[str]
    SourcePath: NotRequired[str]
    SourceType: NotRequired[str]
    TargetTable: NotRequired[str]
    TargetPath: NotRequired[str]
    TargetType: NotRequired[str]


class GetMaterializedViewRefreshTaskRunRequestTypeDef(TypedDict):
    CatalogId: str
    MaterializedViewRefreshTaskRunId: str


class MaterializedViewRefreshTaskRunTypeDef(TypedDict):
    CustomerId: NotRequired[str]
    MaterializedViewRefreshTaskRunId: NotRequired[str]
    DatabaseName: NotRequired[str]
    TableName: NotRequired[str]
    CatalogId: NotRequired[str]
    Role: NotRequired[str]
    Status: NotRequired[MaterializedViewRefreshStateType]
    CreationTime: NotRequired[datetime]
    LastUpdated: NotRequired[datetime]
    StartTime: NotRequired[datetime]
    EndTime: NotRequired[datetime]
    ErrorMessage: NotRequired[str]
    DPUSeconds: NotRequired[float]
    RefreshType: NotRequired[MaterializedViewRefreshTypeType]
    ProcessedBytes: NotRequired[int]


class GetPartitionIndexesRequestTypeDef(TypedDict):
    DatabaseName: str
    TableName: str
    CatalogId: NotRequired[str]
    NextToken: NotRequired[str]


class SegmentTypeDef(TypedDict):
    SegmentNumber: int
    TotalSegments: int


class GetResourcePoliciesRequestTypeDef(TypedDict):
    NextToken: NotRequired[str]
    MaxResults: NotRequired[int]


class GluePolicyTypeDef(TypedDict):
    PolicyInJson: NotRequired[str]
    PolicyHash: NotRequired[str]
    CreateTime: NotRequired[datetime]
    UpdateTime: NotRequired[datetime]


class GetResourcePolicyRequestTypeDef(TypedDict):
    ResourceArn: NotRequired[str]


class SchemaVersionNumberTypeDef(TypedDict):
    LatestVersion: NotRequired[bool]
    VersionNumber: NotRequired[int]


class GetSecurityConfigurationRequestTypeDef(TypedDict):
    Name: str


class GetSecurityConfigurationsRequestTypeDef(TypedDict):
    MaxResults: NotRequired[int]
    NextToken: NotRequired[str]


class GetSessionEndpointRequestTypeDef(TypedDict):
    SessionId: str


class SessionEndpointTypeDef(TypedDict):
    Url: str
    AuthToken: str
    AuthTokenExpirationTime: datetime


class GetSessionRequestTypeDef(TypedDict):
    Id: str
    RequestOrigin: NotRequired[str]


class GetStatementRequestTypeDef(TypedDict):
    SessionId: str
    Id: int
    RequestOrigin: NotRequired[str]


class GetSystemLogsForJobRunRequestTypeDef(TypedDict):
    JobName: str
    RunId: str


class GetSystemLogsForSessionRequestTypeDef(TypedDict):
    Id: str


class GetSystemTableRequestTypeDef(TypedDict):
    SystemTableType: str


class SystemTableEncryptionConfigurationTypeDef(TypedDict):
    EncryptionType: str
    KmsKeyArn: NotRequired[str]


GetTableOptimizerRequestTypeDef = TypedDict(
    "GetTableOptimizerRequestTypeDef",
    {
        "CatalogId": str,
        "DatabaseName": str,
        "TableName": str,
        "Type": TableOptimizerTypeType,
    },
)


class GetTagsRequestTypeDef(TypedDict):
    ResourceArn: str


class GetTriggerRequestTypeDef(TypedDict):
    Name: str


class GetTriggersRequestTypeDef(TypedDict):
    NextToken: NotRequired[str]
    DependentJobName: NotRequired[str]
    MaxResults: NotRequired[int]


class SupportedDialectTypeDef(TypedDict):
    Dialect: NotRequired[ViewDialectType]
    DialectVersion: NotRequired[str]


class GetUsageProfileRequestTypeDef(TypedDict):
    Name: str


class GetUserDefinedFunctionRequestTypeDef(TypedDict):
    DatabaseName: str
    FunctionName: str
    CatalogId: NotRequired[str]


class GetUserDefinedFunctionsRequestTypeDef(TypedDict):
    Pattern: str
    CatalogId: NotRequired[str]
    DatabaseName: NotRequired[str]
    FunctionType: NotRequired[FunctionTypeType]
    NextToken: NotRequired[str]
    MaxResults: NotRequired[int]


class GetWorkflowRequestTypeDef(TypedDict):
    Name: str
    IncludeGraph: NotRequired[bool]


class GetWorkflowRunPropertiesRequestTypeDef(TypedDict):
    Name: str
    RunId: str


class GetWorkflowRunRequestTypeDef(TypedDict):
    Name: str
    RunId: str
    IncludeGraph: NotRequired[bool]


class GetWorkflowRunsRequestTypeDef(TypedDict):
    Name: str
    IncludeGraph: NotRequired[bool]
    NextToken: NotRequired[str]
    MaxResults: NotRequired[int]


class GlossaryItemTypeDef(TypedDict):
    Id: NotRequired[str]
    Name: NotRequired[str]
    Description: NotRequired[str]
    CreatedAt: NotRequired[datetime]
    UpdatedAt: NotRequired[datetime]


class GlossaryTermItemTypeDef(TypedDict):
    Id: NotRequired[str]
    Name: NotRequired[str]
    ShortDescription: NotRequired[str]
    CreatedAt: NotRequired[datetime]
    UpdatedAt: NotRequired[datetime]


GlueStudioSchemaColumnTypeDef = TypedDict(
    "GlueStudioSchemaColumnTypeDef",
    {
        "Name": str,
        "Type": NotRequired[str],
        "GlueStudioType": NotRequired[str],
    },
)


class GlueTableTypeDef(TypedDict):
    DatabaseName: str
    TableName: str
    CatalogId: NotRequired[str]
    ConnectionName: NotRequired[str]
    AdditionalOptions: NotRequired[Mapping[str, str]]


class S3SourceAdditionalOptionsTypeDef(TypedDict):
    BoundedSize: NotRequired[int]
    BoundedFiles: NotRequired[int]


class IcebergEncryptedKeyTypeDef(TypedDict):
    KeyId: str
    EncryptedKeyMetadata: str
    EncryptedById: NotRequired[str]
    Properties: NotRequired[Mapping[str, str]]


class IcebergOrphanFileDeletionConfigurationTypeDef(TypedDict):
    orphanFileRetentionPeriodInDays: NotRequired[int]
    location: NotRequired[str]
    runRateInHours: NotRequired[int]


class IcebergOrphanFileDeletionMetricsTypeDef(TypedDict):
    NumberOfOrphanFilesDeleted: NotRequired[int]
    DpuHours: NotRequired[float]
    NumberOfDpus: NotRequired[int]
    JobDurationInHour: NotRequired[float]


class IcebergPartitionFieldTypeDef(TypedDict):
    SourceId: int
    Transform: str
    Name: str
    FieldId: NotRequired[int]


class IcebergRetentionConfigurationTypeDef(TypedDict):
    snapshotRetentionPeriodInDays: NotRequired[int]
    numberOfSnapshotsToRetain: NotRequired[int]
    cleanExpiredFiles: NotRequired[bool]
    runRateInHours: NotRequired[int]


class IcebergRetentionMetricsTypeDef(TypedDict):
    NumberOfDataFilesDeleted: NotRequired[int]
    NumberOfManifestFilesDeleted: NotRequired[int]
    NumberOfManifestListsDeleted: NotRequired[int]
    DpuHours: NotRequired[float]
    NumberOfDpus: NotRequired[int]
    JobDurationInHour: NotRequired[float]


IcebergStructFieldOutputTypeDef = TypedDict(
    "IcebergStructFieldOutputTypeDef",
    {
        "Id": int,
        "Name": str,
        "Type": dict[str, Any],
        "Required": bool,
        "Doc": NotRequired[str],
        "InitialDefault": NotRequired[dict[str, Any]],
        "WriteDefault": NotRequired[dict[str, Any]],
    },
)


class IcebergSortFieldTypeDef(TypedDict):
    SourceId: int
    Transform: str
    Direction: IcebergSortDirectionType
    NullOrder: IcebergNullOrderType


IcebergStructFieldTypeDef = TypedDict(
    "IcebergStructFieldTypeDef",
    {
        "Id": int,
        "Name": str,
        "Type": Mapping[str, Any],
        "Required": bool,
        "Doc": NotRequired[str],
        "InitialDefault": NotRequired[Mapping[str, Any]],
        "WriteDefault": NotRequired[Mapping[str, Any]],
    },
)


class ImportCatalogToGlueRequestTypeDef(TypedDict):
    CatalogId: NotRequired[str]


class ImportLabelsTaskRunPropertiesTypeDef(TypedDict):
    InputS3Path: NotRequired[str]
    Replace: NotRequired[bool]


class IntegrationConfigTypeDef(TypedDict):
    RefreshInterval: NotRequired[str]
    SourceProperties: NotRequired[Mapping[str, str]]
    ContinuousSync: NotRequired[bool]
    TargetNamespace: NotRequired[str]


class IntegrationPartitionTypeDef(TypedDict):
    FieldName: NotRequired[str]
    FunctionSpec: NotRequired[str]
    ConversionSpec: NotRequired[str]


class IntegrationResourcePropertyFilterTypeDef(TypedDict):
    Name: NotRequired[str]
    Values: NotRequired[Sequence[str]]


class IntegrationTablePropertiesFilterTypeDef(TypedDict):
    Name: NotRequired[str]
    Values: NotRequired[Sequence[str]]


class IterableFormListItemTypeDef(TypedDict):
    ItemId: NotRequired[str]
    ItemName: NotRequired[str]
    Description: NotRequired[str]
    GlossaryTerms: NotRequired[list[str]]


class JDBCConnectorOptionsOutputTypeDef(TypedDict):
    FilterPredicate: NotRequired[str]
    PartitionColumn: NotRequired[str]
    LowerBound: NotRequired[int]
    UpperBound: NotRequired[int]
    NumPartitions: NotRequired[int]
    JobBookmarkKeys: NotRequired[list[str]]
    JobBookmarkKeysSortOrder: NotRequired[str]
    DataTypeMapping: NotRequired[dict[JDBCDataTypeType, GlueRecordTypeType]]


class JDBCConnectorOptionsTypeDef(TypedDict):
    FilterPredicate: NotRequired[str]
    PartitionColumn: NotRequired[str]
    LowerBound: NotRequired[int]
    UpperBound: NotRequired[int]
    NumPartitions: NotRequired[int]
    JobBookmarkKeys: NotRequired[Sequence[str]]
    JobBookmarkKeysSortOrder: NotRequired[str]
    DataTypeMapping: NotRequired[Mapping[JDBCDataTypeType, GlueRecordTypeType]]


class PredecessorTypeDef(TypedDict):
    JobName: NotRequired[str]
    RunId: NotRequired[str]


class JoinColumnOutputTypeDef(TypedDict):
    From: str
    Keys: list[list[str]]


class JoinColumnTypeDef(TypedDict):
    From: str
    Keys: Sequence[Sequence[str]]


KeySchemaElementTypeDef = TypedDict(
    "KeySchemaElementTypeDef",
    {
        "Name": str,
        "Type": str,
    },
)


class LabelingSetGenerationTaskRunPropertiesTypeDef(TypedDict):
    OutputS3Path: NotRequired[str]


class LineageExportTypeDef(TypedDict):
    S3TablesExport: NotRequired[ExportSettingType]


class ListAssetTypesRequestTypeDef(TypedDict):
    MaxResults: NotRequired[int]
    NextToken: NotRequired[str]


class ListBlueprintsRequestTypeDef(TypedDict):
    NextToken: NotRequired[str]
    MaxResults: NotRequired[int]
    Tags: NotRequired[Mapping[str, str]]


class ListColumnStatisticsTaskRunsRequestTypeDef(TypedDict):
    MaxResults: NotRequired[int]
    NextToken: NotRequired[str]


class ListConnectionTypesRequestTypeDef(TypedDict):
    MaxResults: NotRequired[int]
    NextToken: NotRequired[str]


class ListCrawlersRequestTypeDef(TypedDict):
    MaxResults: NotRequired[int]
    NextToken: NotRequired[str]
    Tags: NotRequired[Mapping[str, str]]


class ListCustomEntityTypesRequestTypeDef(TypedDict):
    NextToken: NotRequired[str]
    MaxResults: NotRequired[int]
    Tags: NotRequired[Mapping[str, str]]


class ListDataQualityEvaluationConfigsRequestTypeDef(TypedDict):
    Level: NotRequired[DataQualityEvaluationConfigLevelType]
    MaxResults: NotRequired[int]
    NextToken: NotRequired[str]


class ListDevEndpointsRequestTypeDef(TypedDict):
    NextToken: NotRequired[str]
    MaxResults: NotRequired[int]
    Tags: NotRequired[Mapping[str, str]]


class ListEntitiesRequestTypeDef(TypedDict):
    ConnectionName: NotRequired[str]
    CatalogId: NotRequired[str]
    ParentEntityName: NotRequired[str]
    NextToken: NotRequired[str]
    DataStoreApiVersion: NotRequired[str]


class ListFormTypesRequestTypeDef(TypedDict):
    MaxResults: NotRequired[int]
    NextToken: NotRequired[str]


class ListGlossariesRequestTypeDef(TypedDict):
    MaxResults: NotRequired[int]
    NextToken: NotRequired[str]


class ListGlossaryTermsRequestTypeDef(TypedDict):
    GlossaryIdentifier: str
    MaxResults: NotRequired[int]
    NextToken: NotRequired[str]


class ListIterableFormsRequestTypeDef(TypedDict):
    AssetIdentifier: str
    IterableFormName: str
    MaxResults: NotRequired[int]
    NextToken: NotRequired[str]


class ListJobsRequestTypeDef(TypedDict):
    NextToken: NotRequired[str]
    MaxResults: NotRequired[int]
    Tags: NotRequired[Mapping[str, str]]


class ListMaterializedViewRefreshTaskRunsRequestTypeDef(TypedDict):
    CatalogId: str
    DatabaseName: NotRequired[str]
    TableName: NotRequired[str]
    MaxResults: NotRequired[int]
    NextToken: NotRequired[str]


class ListRegistriesInputTypeDef(TypedDict):
    MaxResults: NotRequired[int]
    NextToken: NotRequired[str]


class RegistryListItemTypeDef(TypedDict):
    RegistryName: NotRequired[str]
    RegistryArn: NotRequired[str]
    Description: NotRequired[str]
    Status: NotRequired[RegistryStatusType]
    CreatedTime: NotRequired[str]
    UpdatedTime: NotRequired[str]


class SchemaVersionListItemTypeDef(TypedDict):
    SchemaArn: NotRequired[str]
    SchemaVersionId: NotRequired[str]
    VersionNumber: NotRequired[int]
    Status: NotRequired[SchemaVersionStatusType]
    CreatedTime: NotRequired[str]


class SchemaListItemTypeDef(TypedDict):
    RegistryName: NotRequired[str]
    SchemaName: NotRequired[str]
    SchemaArn: NotRequired[str]
    Description: NotRequired[str]
    SchemaStatus: NotRequired[SchemaStatusType]
    CreatedTime: NotRequired[str]
    UpdatedTime: NotRequired[str]


class ListSessionsRequestTypeDef(TypedDict):
    NextToken: NotRequired[str]
    MaxResults: NotRequired[int]
    Tags: NotRequired[Mapping[str, str]]
    RequestOrigin: NotRequired[str]


class ListStatementsRequestTypeDef(TypedDict):
    SessionId: str
    RequestOrigin: NotRequired[str]
    NextToken: NotRequired[str]


ListTableOptimizerRunsRequestTypeDef = TypedDict(
    "ListTableOptimizerRunsRequestTypeDef",
    {
        "CatalogId": str,
        "DatabaseName": str,
        "TableName": str,
        "Type": TableOptimizerTypeType,
        "MaxResults": NotRequired[int],
        "NextToken": NotRequired[str],
    },
)


class ListTriggersRequestTypeDef(TypedDict):
    NextToken: NotRequired[str]
    DependentJobName: NotRequired[str]
    MaxResults: NotRequired[int]
    Tags: NotRequired[Mapping[str, str]]


class ListUsageProfilesRequestTypeDef(TypedDict):
    NextToken: NotRequired[str]
    MaxResults: NotRequired[int]


class UsageProfileDefinitionTypeDef(TypedDict):
    Name: NotRequired[str]
    Description: NotRequired[str]
    CreatedOn: NotRequired[datetime]
    LastModifiedOn: NotRequired[datetime]


class ListWorkflowsRequestTypeDef(TypedDict):
    NextToken: NotRequired[str]
    MaxResults: NotRequired[int]


class MLUserDataEncryptionTypeDef(TypedDict):
    MlUserDataEncryptionMode: MLUserDataEncryptionModeStringType
    KmsKeyId: NotRequired[str]


class MappingTypeDef(TypedDict):
    ToKey: NotRequired[str]
    FromPath: NotRequired[Sequence[str]]
    FromType: NotRequired[str]
    ToType: NotRequired[str]
    Dropped: NotRequired[bool]
    Children: NotRequired[Sequence[Mapping[str, Any]]]


class MergeTypeDef(TypedDict):
    Name: str
    Inputs: Sequence[str]
    Source: str
    PrimaryKeys: Sequence[Sequence[str]]


class OtherMetadataValueListItemTypeDef(TypedDict):
    MetadataValue: NotRequired[str]
    CreatedTime: NotRequired[str]


class MetadataKeyValuePairTypeDef(TypedDict):
    MetadataKey: NotRequired[str]
    MetadataValue: NotRequired[str]


class MicrosoftSQLServerCatalogTargetTypeDef(TypedDict):
    Name: str
    Inputs: Sequence[str]
    Database: str
    Table: str


class MySQLCatalogTargetTypeDef(TypedDict):
    Name: str
    Inputs: Sequence[str]
    Database: str
    Table: str


class OAuth2ClientApplicationTypeDef(TypedDict):
    UserManagedClientApplicationClientId: NotRequired[str]
    AWSManagedClientApplicationReference: NotRequired[str]


class OAuth2CredentialsTypeDef(TypedDict):
    UserManagedClientApplicationClientSecret: NotRequired[str]
    AccessToken: NotRequired[str]
    RefreshToken: NotRequired[str]
    JwtToken: NotRequired[str]


class OracleSQLCatalogTargetTypeDef(TypedDict):
    Name: str
    Inputs: Sequence[str]
    Database: str
    Table: str


class OrderTypeDef(TypedDict):
    Column: str
    SortOrder: int


class PIIDetectionTypeDef(TypedDict):
    Name: str
    Inputs: Sequence[str]
    PiiType: PiiTypeType
    EntityTypesToDetect: Sequence[str]
    OutputColumnName: NotRequired[str]
    SampleFraction: NotRequired[float]
    ThresholdFraction: NotRequired[float]
    MaskValue: NotRequired[str]
    RedactText: NotRequired[str]
    RedactChar: NotRequired[str]
    MatchPattern: NotRequired[str]
    NumLeftCharsToExclude: NotRequired[int]
    NumRightCharsToExclude: NotRequired[int]
    DetectionParameters: NotRequired[str]
    DetectionSensitivity: NotRequired[str]


class PartitionValueListTypeDef(TypedDict):
    Values: Sequence[str]


class PhysicalConnectionRequirementsTypeDef(TypedDict):
    SubnetId: NotRequired[str]
    SecurityGroupIdList: NotRequired[Sequence[str]]
    AvailabilityZone: NotRequired[str]


class PostLineageEventRequestTypeDef(TypedDict):
    Event: str


class PostgreSQLCatalogTargetTypeDef(TypedDict):
    Name: str
    Inputs: Sequence[str]
    Database: str
    Table: str


class PropertyPredicateTypeDef(TypedDict):
    Key: NotRequired[str]
    Value: NotRequired[str]
    Comparator: NotRequired[ComparatorType]


class PutAttachmentRequestTypeDef(TypedDict):
    AssetIdentifier: str
    AttachmentName: str
    Content: str
    IterableFormName: NotRequired[str]
    ItemIdentifier: NotRequired[str]
    FormTypeIdentifier: NotRequired[str]
    ClientToken: NotRequired[str]


class PutCatalogDiscoveryInputTypeDef(TypedDict):
    Mode: NotRequired[CatalogDiscoveryModeType]


class PutDataQualityProfileAnnotationRequestTypeDef(TypedDict):
    ProfileId: str
    InclusionAnnotation: InclusionAnnotationValueType


class PutFormTypeRequestTypeDef(TypedDict):
    Name: str
    Schema: str
    ClientToken: NotRequired[str]


class PutResourcePolicyRequestTypeDef(TypedDict):
    PolicyInJson: str
    ResourceArn: NotRequired[str]
    PolicyHashCondition: NotRequired[str]
    PolicyExistsCondition: NotRequired[ExistConditionType]
    EnableHybrid: NotRequired[EnableHybridValuesType]


class PutWorkflowRunPropertiesRequestTypeDef(TypedDict):
    Name: str
    RunId: str
    RunProperties: Mapping[str, str]


class RLSPropertiesTypeDef(TypedDict):
    DefaultRLSPolicy: NotRequired[str]


class RecipeActionOutputTypeDef(TypedDict):
    Operation: str
    Parameters: NotRequired[dict[str, str]]


class RecipeActionTypeDef(TypedDict):
    Operation: str
    Parameters: NotRequired[Mapping[str, str]]


class RecipeReferenceTypeDef(TypedDict):
    RecipeArn: str
    RecipeVersion: str


class UpsertRedshiftTargetOptionsOutputTypeDef(TypedDict):
    TableLocation: NotRequired[str]
    ConnectionName: NotRequired[str]
    UpsertKeys: NotRequired[list[str]]


class RenameFieldTypeDef(TypedDict):
    Name: str
    Inputs: Sequence[str]
    SourcePath: Sequence[str]
    TargetPath: Sequence[str]


class ResetJobBookmarkRequestTypeDef(TypedDict):
    JobName: str
    RunId: NotRequired[str]


class ResourceUriOutputTypeDef(TypedDict):
    ResourceType: NotRequired[ResourceTypeType]
    Uri: NotRequired[str]
    LastModified: NotRequired[datetime]


class ResponseConfigurationTypeDef(TypedDict):
    ResultPath: str
    ErrorPath: NotRequired[str]


class ResumeWorkflowRunRequestTypeDef(TypedDict):
    Name: str
    RunId: str
    NodeIds: Sequence[str]


class RunIdentifierTypeDef(TypedDict):
    RunId: NotRequired[str]
    JobRunId: NotRequired[str]


class RunMetricsTypeDef(TypedDict):
    NumberOfBytesCompacted: NotRequired[str]
    NumberOfFilesCompacted: NotRequired[str]
    NumberOfDpus: NotRequired[str]
    JobDurationInHour: NotRequired[str]


class RunStatementRequestTypeDef(TypedDict):
    SessionId: str
    Code: str
    RequestOrigin: NotRequired[str]


class S3DirectSourceAdditionalOptionsTypeDef(TypedDict):
    BoundedSize: NotRequired[int]
    BoundedFiles: NotRequired[int]
    EnableSamplePath: NotRequired[bool]
    SamplePath: NotRequired[str]


class SearchSortTypeDef(TypedDict):
    Attribute: str
    Order: NotRequired[SearchSortOrderType]


class SearchResultItemTypeDef(TypedDict):
    Id: NotRequired[str]
    Name: NotRequired[str]
    Description: NotRequired[str]
    CreatedAt: NotRequired[datetime]
    UpdatedAt: NotRequired[datetime]
    AssetTypeId: NotRequired[str]


class SearchFilterValueTypeDef(TypedDict):
    StringValue: NotRequired[str]
    LongValue: NotRequired[int]


class SearchMapFilterValueTypeDef(TypedDict):
    StringValue: NotRequired[str]


class SortCriterionTypeDef(TypedDict):
    FieldName: NotRequired[str]
    Sort: NotRequired[SortType]


class SelectFieldsTypeDef(TypedDict):
    Name: str
    Inputs: Sequence[str]
    Paths: Sequence[Sequence[str]]


class SelectFromCollectionTypeDef(TypedDict):
    Name: str
    Inputs: Sequence[str]
    Index: int


class SerDeInfoOutputTypeDef(TypedDict):
    Name: NotRequired[str]
    SerializationLibrary: NotRequired[str]
    Parameters: NotRequired[dict[str, str]]


class SerDeInfoTypeDef(TypedDict):
    Name: NotRequired[str]
    SerializationLibrary: NotRequired[str]
    Parameters: NotRequired[Mapping[str, str]]


class SkewedInfoOutputTypeDef(TypedDict):
    SkewedColumnNames: NotRequired[list[str]]
    SkewedColumnValues: NotRequired[list[str]]
    SkewedColumnValueLocationMaps: NotRequired[dict[str, str]]


class SkewedInfoTypeDef(TypedDict):
    SkewedColumnNames: NotRequired[Sequence[str]]
    SkewedColumnValues: NotRequired[Sequence[str]]
    SkewedColumnValueLocationMaps: NotRequired[Mapping[str, str]]


class SourceTableConfigTypeDef(TypedDict):
    Fields: NotRequired[Sequence[str]]
    FilterPredicate: NotRequired[str]
    PrimaryKey: NotRequired[Sequence[str]]
    RecordUpdateField: NotRequired[str]


class SqlAliasTypeDef(TypedDict):
    From: str
    Alias: str


class SpigotTypeDef(TypedDict):
    Name: str
    Inputs: Sequence[str]
    Path: str
    Topk: NotRequired[int]
    Prob: NotRequired[float]


class SplitFieldsTypeDef(TypedDict):
    Name: str
    Inputs: Sequence[str]
    Paths: Sequence[Sequence[str]]


class StartBlueprintRunRequestTypeDef(TypedDict):
    BlueprintName: str
    RoleArn: str
    Parameters: NotRequired[str]


class StartColumnStatisticsTaskRunRequestTypeDef(TypedDict):
    DatabaseName: str
    TableName: str
    Role: str
    ColumnNameList: NotRequired[Sequence[str]]
    SampleSize: NotRequired[float]
    CatalogID: NotRequired[str]
    SecurityConfiguration: NotRequired[str]


class StartColumnStatisticsTaskRunScheduleRequestTypeDef(TypedDict):
    DatabaseName: str
    TableName: str
    CatalogID: NotRequired[str]


class StartCrawlerRequestTypeDef(TypedDict):
    Name: str


class StartCrawlerScheduleRequestTypeDef(TypedDict):
    CrawlerName: str


class StartExportLabelsTaskRunRequestTypeDef(TypedDict):
    TransformId: str
    OutputS3Path: str


class StartImportLabelsTaskRunRequestTypeDef(TypedDict):
    TransformId: str
    InputS3Path: str
    ReplaceAllLabels: NotRequired[bool]


class StartJobUpgradeAnalysisRequestTypeDef(TypedDict):
    jobName: str
    analysisId: NotRequired[str]
    upgradeConsent: NotRequired[UpgradeConsentType]


class StartMLEvaluationTaskRunRequestTypeDef(TypedDict):
    TransformId: str


class StartMLLabelingSetGenerationTaskRunRequestTypeDef(TypedDict):
    TransformId: str
    OutputS3Path: str


class StartMaterializedViewRefreshTaskRunRequestTypeDef(TypedDict):
    CatalogId: str
    DatabaseName: str
    TableName: str
    FullRefresh: NotRequired[bool]


class StartTriggerRequestTypeDef(TypedDict):
    Name: str


class StartWorkflowRunRequestTypeDef(TypedDict):
    Name: str
    RunProperties: NotRequired[Mapping[str, str]]


class StartingEventBatchConditionTypeDef(TypedDict):
    BatchSize: NotRequired[int]
    BatchWindow: NotRequired[int]


class StatementOutputDataTypeDef(TypedDict):
    TextPlain: NotRequired[str]


class TimestampedInclusionAnnotationOutputTypeDef(TypedDict):
    Value: NotRequired[InclusionAnnotationValueType]
    LastModifiedOn: NotRequired[datetime]


class StopColumnStatisticsTaskRunRequestTypeDef(TypedDict):
    DatabaseName: str
    TableName: str
    CatalogID: NotRequired[str]


class StopColumnStatisticsTaskRunScheduleRequestTypeDef(TypedDict):
    DatabaseName: str
    TableName: str
    CatalogID: NotRequired[str]


class StopCrawlerRequestTypeDef(TypedDict):
    Name: str


class StopCrawlerScheduleRequestTypeDef(TypedDict):
    CrawlerName: str


class StopJobUpgradeAnalysisRequestTypeDef(TypedDict):
    jobName: str
    analysisId: str


class StopMaterializedViewRefreshTaskRunRequestTypeDef(TypedDict):
    CatalogId: str
    DatabaseName: str
    TableName: str


class StopSessionRequestTypeDef(TypedDict):
    Id: str
    RequestOrigin: NotRequired[str]


class StopTriggerRequestTypeDef(TypedDict):
    Name: str


class StopWorkflowRunRequestTypeDef(TypedDict):
    Name: str
    RunId: str


class SubObjectStatisticsTypeDef(TypedDict):
    SourceType: NotRequired[SubObjectSourceTypeType]
    GlueVersionId: NotRequired[str]
    PartitionCount: NotRequired[int]
    FileCount: NotRequired[int]
    TotalFileBytes: NotRequired[int]


class TableIdentifierTypeDef(TypedDict):
    CatalogId: NotRequired[str]
    DatabaseName: NotRequired[str]
    Name: NotRequired[str]
    Region: NotRequired[str]


class TableOptimizerVpcConfigurationTypeDef(TypedDict):
    glueConnectionName: NotRequired[str]


class TagResourceRequestTypeDef(TypedDict):
    ResourceArn: str
    TagsToAdd: Mapping[str, str]


TransformConfigParameterTypeDef = TypedDict(
    "TransformConfigParameterTypeDef",
    {
        "Name": str,
        "Type": ParamTypeType,
        "ValidationRule": NotRequired[str],
        "ValidationMessage": NotRequired[str],
        "Value": NotRequired[Sequence[str]],
        "ListType": NotRequired[ParamTypeType],
        "IsOptional": NotRequired[bool],
    },
)


class UnionTypeDef(TypedDict):
    Name: str
    Inputs: Sequence[str]
    UnionType: UnionTypeType


class UntagResourceRequestTypeDef(TypedDict):
    ResourceArn: str
    TagsToRemove: Sequence[str]


class UpdateAssetRequestTypeDef(TypedDict):
    Identifier: str
    Name: NotRequired[str]
    Description: NotRequired[str]
    ClientToken: NotRequired[str]


class UpdateBlueprintRequestTypeDef(TypedDict):
    Name: str
    BlueprintLocation: str
    Description: NotRequired[str]


class UpdateCsvClassifierRequestTypeDef(TypedDict):
    Name: str
    Delimiter: NotRequired[str]
    QuoteSymbol: NotRequired[str]
    ContainsHeader: NotRequired[CsvHeaderOptionType]
    Header: NotRequired[Sequence[str]]
    DisableValueTrimming: NotRequired[bool]
    AllowSingleColumn: NotRequired[bool]
    CustomDatatypeConfigured: NotRequired[bool]
    CustomDatatypes: NotRequired[Sequence[str]]
    Serde: NotRequired[CsvSerdeOptionType]


class UpdateGrokClassifierRequestTypeDef(TypedDict):
    Name: str
    Classification: NotRequired[str]
    GrokPattern: NotRequired[str]
    CustomPatterns: NotRequired[str]


class UpdateJsonClassifierRequestTypeDef(TypedDict):
    Name: str
    JsonPath: NotRequired[str]


class UpdateXMLClassifierRequestTypeDef(TypedDict):
    Name: str
    Classification: NotRequired[str]
    RowTag: NotRequired[str]


class UpdateColumnStatisticsTaskSettingsRequestTypeDef(TypedDict):
    DatabaseName: str
    TableName: str
    Role: NotRequired[str]
    Schedule: NotRequired[str]
    ColumnNameList: NotRequired[Sequence[str]]
    SampleSize: NotRequired[float]
    CatalogID: NotRequired[str]
    SecurityConfiguration: NotRequired[str]


class UpdateCrawlerScheduleRequestTypeDef(TypedDict):
    CrawlerName: str
    Schedule: NotRequired[str]


class UpdateDataQualityRulesetRequestTypeDef(TypedDict):
    Name: str
    Description: NotRequired[str]
    Ruleset: NotRequired[str]


class UpdateGlossaryRequestTypeDef(TypedDict):
    Identifier: str
    Name: NotRequired[str]
    Description: NotRequired[str]
    ClientToken: NotRequired[str]


class UpdateGlossaryTermRequestTypeDef(TypedDict):
    Identifier: str
    Name: NotRequired[str]
    ShortDescription: NotRequired[str]
    LongDescription: NotRequired[str]
    ClientToken: NotRequired[str]


class UpdateGlueIdentityCenterConfigurationRequestTypeDef(TypedDict):
    Scopes: NotRequired[Sequence[str]]
    UserBackgroundSessionsEnabled: NotRequired[bool]


class UpdateJobFromSourceControlRequestTypeDef(TypedDict):
    JobName: NotRequired[str]
    Provider: NotRequired[SourceControlProviderType]
    RepositoryName: NotRequired[str]
    RepositoryOwner: NotRequired[str]
    BranchName: NotRequired[str]
    Folder: NotRequired[str]
    CommitId: NotRequired[str]
    AuthStrategy: NotRequired[SourceControlAuthStrategyType]
    AuthToken: NotRequired[str]


class UpdateSourceControlFromJobRequestTypeDef(TypedDict):
    JobName: NotRequired[str]
    Provider: NotRequired[SourceControlProviderType]
    RepositoryName: NotRequired[str]
    RepositoryOwner: NotRequired[str]
    BranchName: NotRequired[str]
    Folder: NotRequired[str]
    CommitId: NotRequired[str]
    AuthStrategy: NotRequired[SourceControlAuthStrategyType]
    AuthToken: NotRequired[str]


class UpdateWorkflowRequestTypeDef(TypedDict):
    Name: str
    Description: NotRequired[str]
    DefaultRunProperties: NotRequired[Mapping[str, str]]
    MaxConcurrentRuns: NotRequired[int]


class UpsertRedshiftTargetOptionsTypeDef(TypedDict):
    TableLocation: NotRequired[str]
    ConnectionName: NotRequired[str]
    UpsertKeys: NotRequired[Sequence[str]]


class ViewRepresentationInputTypeDef(TypedDict):
    Dialect: NotRequired[ViewDialectType]
    DialectVersion: NotRequired[str]
    ViewOriginalText: NotRequired[str]
    ValidationConnection: NotRequired[str]
    ViewExpandedText: NotRequired[str]


class ViewRepresentationTypeDef(TypedDict):
    Dialect: NotRequired[ViewDialectType]
    DialectVersion: NotRequired[str]
    ViewOriginalText: NotRequired[str]
    ViewExpandedText: NotRequired[str]
    ValidationConnection: NotRequired[str]
    IsStale: NotRequired[bool]


class WorkflowRunStatisticsTypeDef(TypedDict):
    TotalActions: NotRequired[int]
    TimeoutActions: NotRequired[int]
    FailedActions: NotRequired[int]
    StoppedActions: NotRequired[int]
    SucceededActions: NotRequired[int]
    RunningActions: NotRequired[int]
    ErroredActions: NotRequired[int]
    WaitingActions: NotRequired[int]


class ActionOutputTypeDef(TypedDict):
    JobName: NotRequired[str]
    Arguments: NotRequired[dict[str, str]]
    Timeout: NotRequired[int]
    SecurityConfiguration: NotRequired[str]
    NotificationProperty: NotRequired[NotificationPropertyTypeDef]
    CrawlerName: NotRequired[str]


class ActionTypeDef(TypedDict):
    JobName: NotRequired[str]
    Arguments: NotRequired[Mapping[str, str]]
    Timeout: NotRequired[int]
    SecurityConfiguration: NotRequired[str]
    NotificationProperty: NotRequired[NotificationPropertyTypeDef]
    CrawlerName: NotRequired[str]


class StartJobRunRequestTypeDef(TypedDict):
    JobName: str
    JobRunQueuingEnabled: NotRequired[bool]
    JobRunId: NotRequired[str]
    Arguments: NotRequired[Mapping[str, str]]
    AllocatedCapacity: NotRequired[int]
    Timeout: NotRequired[int]
    MaxCapacity: NotRequired[float]
    SecurityConfiguration: NotRequired[str]
    NotificationProperty: NotRequired[NotificationPropertyTypeDef]
    WorkerType: NotRequired[WorkerTypeType]
    NumberOfWorkers: NotRequired[int]
    ExecutionClass: NotRequired[ExecutionClassType]
    ExecutionRoleSessionPolicy: NotRequired[str]


class AggregateOutputTypeDef(TypedDict):
    Name: str
    Inputs: list[str]
    Groups: list[list[str]]
    Aggs: list[AggregateOperationOutputTypeDef]


AggregateOperationUnionTypeDef = Union[AggregateOperationTypeDef, AggregateOperationOutputTypeDef]
PropertyTypeDef = TypedDict(
    "PropertyTypeDef",
    {
        "Name": str,
        "Description": str,
        "Required": bool,
        "PropertyTypes": list[PropertyTypeType],
        "DefaultValue": NotRequired[str],
        "AllowedValues": NotRequired[list[AllowedValueTypeDef]],
        "DataOperationScopes": NotRequired[list[DataOperationType]],
        "KeyOverride": NotRequired[str],
        "PropertyLocation": NotRequired[PropertyLocationType],
    },
)


class AmazonRedshiftNodeDataOutputTypeDef(TypedDict):
    AccessType: NotRequired[str]
    SourceType: NotRequired[str]
    Connection: NotRequired[OptionTypeDef]
    Schema: NotRequired[OptionTypeDef]
    Table: NotRequired[OptionTypeDef]
    CatalogDatabase: NotRequired[OptionTypeDef]
    CatalogTable: NotRequired[OptionTypeDef]
    CatalogRedshiftSchema: NotRequired[str]
    CatalogRedshiftTable: NotRequired[str]
    TempDir: NotRequired[str]
    IamRole: NotRequired[OptionTypeDef]
    AdvancedOptions: NotRequired[list[AmazonRedshiftAdvancedOptionTypeDef]]
    SampleQuery: NotRequired[str]
    PreAction: NotRequired[str]
    PostAction: NotRequired[str]
    Action: NotRequired[str]
    TablePrefix: NotRequired[str]
    Upsert: NotRequired[bool]
    MergeAction: NotRequired[str]
    MergeWhenMatched: NotRequired[str]
    MergeWhenNotMatched: NotRequired[str]
    MergeClause: NotRequired[str]
    CrawlerConnection: NotRequired[str]
    TableSchema: NotRequired[list[OptionTypeDef]]
    StagingTable: NotRequired[str]
    SelectedColumns: NotRequired[list[OptionTypeDef]]


class AmazonRedshiftNodeDataTypeDef(TypedDict):
    AccessType: NotRequired[str]
    SourceType: NotRequired[str]
    Connection: NotRequired[OptionTypeDef]
    Schema: NotRequired[OptionTypeDef]
    Table: NotRequired[OptionTypeDef]
    CatalogDatabase: NotRequired[OptionTypeDef]
    CatalogTable: NotRequired[OptionTypeDef]
    CatalogRedshiftSchema: NotRequired[str]
    CatalogRedshiftTable: NotRequired[str]
    TempDir: NotRequired[str]
    IamRole: NotRequired[OptionTypeDef]
    AdvancedOptions: NotRequired[Sequence[AmazonRedshiftAdvancedOptionTypeDef]]
    SampleQuery: NotRequired[str]
    PreAction: NotRequired[str]
    PostAction: NotRequired[str]
    Action: NotRequired[str]
    TablePrefix: NotRequired[str]
    Upsert: NotRequired[bool]
    MergeAction: NotRequired[str]
    MergeWhenMatched: NotRequired[str]
    MergeWhenNotMatched: NotRequired[str]
    MergeClause: NotRequired[str]
    CrawlerConnection: NotRequired[str]
    TableSchema: NotRequired[Sequence[OptionTypeDef]]
    StagingTable: NotRequired[str]
    SelectedColumns: NotRequired[Sequence[OptionTypeDef]]


class SnowflakeNodeDataOutputTypeDef(TypedDict):
    SourceType: NotRequired[str]
    Connection: NotRequired[OptionTypeDef]
    Schema: NotRequired[str]
    Table: NotRequired[str]
    Database: NotRequired[str]
    TempDir: NotRequired[str]
    IamRole: NotRequired[OptionTypeDef]
    AdditionalOptions: NotRequired[dict[str, str]]
    SampleQuery: NotRequired[str]
    PreAction: NotRequired[str]
    PostAction: NotRequired[str]
    Action: NotRequired[str]
    Upsert: NotRequired[bool]
    MergeAction: NotRequired[str]
    MergeWhenMatched: NotRequired[str]
    MergeWhenNotMatched: NotRequired[str]
    MergeClause: NotRequired[str]
    StagingTable: NotRequired[str]
    SelectedColumns: NotRequired[list[OptionTypeDef]]
    AutoPushdown: NotRequired[bool]
    TableSchema: NotRequired[list[OptionTypeDef]]


class SnowflakeNodeDataTypeDef(TypedDict):
    SourceType: NotRequired[str]
    Connection: NotRequired[OptionTypeDef]
    Schema: NotRequired[str]
    Table: NotRequired[str]
    Database: NotRequired[str]
    TempDir: NotRequired[str]
    IamRole: NotRequired[OptionTypeDef]
    AdditionalOptions: NotRequired[Mapping[str, str]]
    SampleQuery: NotRequired[str]
    PreAction: NotRequired[str]
    PostAction: NotRequired[str]
    Action: NotRequired[str]
    Upsert: NotRequired[bool]
    MergeAction: NotRequired[str]
    MergeWhenMatched: NotRequired[str]
    MergeWhenNotMatched: NotRequired[str]
    MergeClause: NotRequired[str]
    StagingTable: NotRequired[str]
    SelectedColumns: NotRequired[Sequence[OptionTypeDef]]
    AutoPushdown: NotRequired[bool]
    TableSchema: NotRequired[Sequence[OptionTypeDef]]


ApplyMappingOutputTypeDef = TypedDict(
    "ApplyMappingOutputTypeDef",
    {
        "Name": str,
        "Inputs": list[str],
        "Mapping": list[MappingOutputTypeDef],
    },
)
ApplyMappingPaginatorTypeDef = TypedDict(
    "ApplyMappingPaginatorTypeDef",
    {
        "Name": str,
        "Inputs": list[str],
        "Mapping": list[MappingPaginatorTypeDef],
    },
)


class IterableFormItemTypeDef(TypedDict):
    ItemId: NotRequired[str]
    ItemName: NotRequired[str]
    GlossaryTerms: NotRequired[list[str]]
    Forms: NotRequired[dict[str, AssetFormEntryTypeDef]]
    Attachments: NotRequired[dict[str, AssetFormEntryTypeDef]]


class PutAssetRequestTypeDef(TypedDict):
    Identifier: str
    Name: str
    Forms: Mapping[str, AssetFormInputTypeDef]
    AssetTypeIdentifier: NotRequired[str]
    Description: NotRequired[str]
    ClientToken: NotRequired[str]


class AssetsExportResultTypeDef(TypedDict):
    S3TablesExport: NotRequired[ExportSettingType]
    S3TablesExportState: NotRequired[S3TablesExportStateTypeDef]


class DataQualityExportResultTypeDef(TypedDict):
    S3TablesExport: NotRequired[ExportSettingType]
    S3TablesExportState: NotRequired[S3TablesExportStateTypeDef]


class LineageExportResultTypeDef(TypedDict):
    S3TablesExport: NotRequired[ExportSettingType]
    S3TablesExportState: NotRequired[S3TablesExportStateTypeDef]


class AssociateGlossaryTermsResponseTypeDef(TypedDict):
    AssetId: str
    IterableFormName: str
    ItemId: str
    GlossaryTerms: list[str]
    ResponseMetadata: ResponseMetadataTypeDef


class BatchPutDataQualityStatisticAnnotationResponseTypeDef(TypedDict):
    FailedInclusionAnnotations: list[AnnotationErrorTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef


class CancelMLTaskRunResponseTypeDef(TypedDict):
    TransformId: str
    TaskRunId: str
    Status: TaskStatusTypeType
    ResponseMetadata: ResponseMetadataTypeDef


class CheckSchemaVersionValidityResponseTypeDef(TypedDict):
    Valid: bool
    Error: str
    ResponseMetadata: ResponseMetadataTypeDef


class CreateBlueprintResponseTypeDef(TypedDict):
    Name: str
    ResponseMetadata: ResponseMetadataTypeDef


class CreateConnectionResponseTypeDef(TypedDict):
    CreateConnectionStatus: ConnectionStatusType
    ResponseMetadata: ResponseMetadataTypeDef


class CreateCustomEntityTypeResponseTypeDef(TypedDict):
    Name: str
    ResponseMetadata: ResponseMetadataTypeDef


class CreateDataQualityEvaluationConfigResponseTypeDef(TypedDict):
    Name: str
    EvaluationRunMode: DataQualityEvaluationRunModeType
    ResponseMetadata: ResponseMetadataTypeDef


class CreateDataQualityRulesetResponseTypeDef(TypedDict):
    Name: str
    ResponseMetadata: ResponseMetadataTypeDef


class CreateDevEndpointResponseTypeDef(TypedDict):
    EndpointName: str
    Status: str
    SecurityGroupIds: list[str]
    SubnetId: str
    RoleArn: str
    YarnEndpointAddress: str
    ZeppelinRemoteSparkInterpreterPort: int
    NumberOfNodes: int
    WorkerType: WorkerTypeType
    GlueVersion: str
    NumberOfWorkers: int
    AvailabilityZone: str
    VpcId: str
    ExtraPythonLibsS3Path: str
    ExtraJarsS3Path: str
    FailureReason: str
    SecurityConfiguration: str
    CreatedTimestamp: datetime
    Arguments: dict[str, str]
    ResponseMetadata: ResponseMetadataTypeDef


class CreateGlossaryResponseTypeDef(TypedDict):
    Id: str
    Name: str
    Description: str
    ResponseMetadata: ResponseMetadataTypeDef


class CreateGlossaryTermResponseTypeDef(TypedDict):
    Id: str
    GlossaryId: str
    Name: str
    ShortDescription: str
    LongDescription: str
    ResponseMetadata: ResponseMetadataTypeDef


class CreateGlueIdentityCenterConfigurationResponseTypeDef(TypedDict):
    ApplicationArn: str
    ResponseMetadata: ResponseMetadataTypeDef


class CreateJobResponseTypeDef(TypedDict):
    Name: str
    ResponseMetadata: ResponseMetadataTypeDef


class CreateMLTransformResponseTypeDef(TypedDict):
    TransformId: str
    ResponseMetadata: ResponseMetadataTypeDef


class CreateRegistryResponseTypeDef(TypedDict):
    RegistryArn: str
    RegistryName: str
    Description: str
    Tags: dict[str, str]
    ResponseMetadata: ResponseMetadataTypeDef


class CreateSchemaResponseTypeDef(TypedDict):
    RegistryName: str
    RegistryArn: str
    SchemaName: str
    SchemaArn: str
    Description: str
    DataFormat: DataFormatType
    Compatibility: CompatibilityType
    SchemaCheckpoint: int
    LatestSchemaVersion: int
    NextSchemaVersion: int
    SchemaStatus: SchemaStatusType
    Tags: dict[str, str]
    SchemaVersionId: str
    SchemaVersionStatus: SchemaVersionStatusType
    ResponseMetadata: ResponseMetadataTypeDef


class CreateScriptResponseTypeDef(TypedDict):
    PythonScript: str
    ScalaCode: str
    ResponseMetadata: ResponseMetadataTypeDef


class CreateSecurityConfigurationResponseTypeDef(TypedDict):
    Name: str
    CreatedTimestamp: datetime
    ResponseMetadata: ResponseMetadataTypeDef


class CreateTriggerResponseTypeDef(TypedDict):
    Name: str
    ResponseMetadata: ResponseMetadataTypeDef


class CreateUsageProfileResponseTypeDef(TypedDict):
    Name: str
    ResponseMetadata: ResponseMetadataTypeDef


class CreateWorkflowResponseTypeDef(TypedDict):
    Name: str
    ResponseMetadata: ResponseMetadataTypeDef


class DeleteAttachmentResponseTypeDef(TypedDict):
    AssetId: str
    IterableFormName: str
    ItemId: str
    AttachmentName: str
    ResponseMetadata: ResponseMetadataTypeDef


class DeleteBlueprintResponseTypeDef(TypedDict):
    Name: str
    ResponseMetadata: ResponseMetadataTypeDef


class DeleteCustomEntityTypeResponseTypeDef(TypedDict):
    Name: str
    ResponseMetadata: ResponseMetadataTypeDef


class DeleteJobResponseTypeDef(TypedDict):
    JobName: str
    ResponseMetadata: ResponseMetadataTypeDef


class DeleteMLTransformResponseTypeDef(TypedDict):
    TransformId: str
    ResponseMetadata: ResponseMetadataTypeDef


class DeleteRegistryResponseTypeDef(TypedDict):
    RegistryName: str
    RegistryArn: str
    Status: RegistryStatusType
    ResponseMetadata: ResponseMetadataTypeDef


class DeleteSchemaResponseTypeDef(TypedDict):
    SchemaArn: str
    SchemaName: str
    Status: SchemaStatusType
    ResponseMetadata: ResponseMetadataTypeDef


class DeleteSessionResponseTypeDef(TypedDict):
    Id: str
    ResponseMetadata: ResponseMetadataTypeDef


class DeleteTriggerResponseTypeDef(TypedDict):
    Name: str
    ResponseMetadata: ResponseMetadataTypeDef


class DeleteWorkflowResponseTypeDef(TypedDict):
    Name: str
    ResponseMetadata: ResponseMetadataTypeDef


class DisassociateGlossaryTermsResponseTypeDef(TypedDict):
    AssetId: str
    IterableFormName: str
    ItemId: str
    GlossaryTerms: list[str]
    ResponseMetadata: ResponseMetadataTypeDef


class GetAssetTypeResponseTypeDef(TypedDict):
    Id: str
    Name: str
    Forms: dict[str, AssetTypeFormOutputTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef


class GetCustomEntityTypeResponseTypeDef(TypedDict):
    Name: str
    RegexString: str
    ContextWords: list[str]
    ResponseMetadata: ResponseMetadataTypeDef


class GetDashboardUrlResponseTypeDef(TypedDict):
    Url: str
    ResponseMetadata: ResponseMetadataTypeDef


class GetDataQualityModelResponseTypeDef(TypedDict):
    Status: DataQualityModelStatusType
    StartedOn: datetime
    CompletedOn: datetime
    FailureReason: str
    ResponseMetadata: ResponseMetadataTypeDef


class GetEntityRecordsResponseTypeDef(TypedDict):
    Records: list[dict[str, Any]]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class GetFormTypeResponseTypeDef(TypedDict):
    Id: str
    Name: str
    Schema: str
    UpdatedAt: datetime
    ResponseMetadata: ResponseMetadataTypeDef


class GetGlossaryResponseTypeDef(TypedDict):
    Id: str
    Name: str
    Description: str
    CreatedAt: datetime
    UpdatedAt: datetime
    ResponseMetadata: ResponseMetadataTypeDef


class GetGlossaryTermResponseTypeDef(TypedDict):
    Id: str
    GlossaryId: str
    Name: str
    ShortDescription: str
    LongDescription: str
    CreatedAt: datetime
    UpdatedAt: datetime
    ResponseMetadata: ResponseMetadataTypeDef


class GetGlueIdentityCenterConfigurationResponseTypeDef(TypedDict):
    ApplicationArn: str
    InstanceArn: str
    Scopes: list[str]
    UserBackgroundSessionsEnabled: bool
    ResponseMetadata: ResponseMetadataTypeDef


class GetJobUpgradeAnalysisResponseTypeDef(TypedDict):
    jobName: str
    analysisId: str
    status: StatusType
    sourceVersion: str
    targetVersion: str
    analysisType: Literal["AUTO_UPGRADE"]
    autoUpgradeEvaluationSummary: str
    errorMessage: str
    autoUpgradeEligibilitySummary: str
    ResponseMetadata: ResponseMetadataTypeDef


class GetPlanResponseTypeDef(TypedDict):
    PythonScript: str
    ScalaCode: str
    ResponseMetadata: ResponseMetadataTypeDef


class GetRegistryResponseTypeDef(TypedDict):
    RegistryName: str
    RegistryArn: str
    Description: str
    Status: RegistryStatusType
    CreatedTime: str
    UpdatedTime: str
    ResponseMetadata: ResponseMetadataTypeDef


class GetResourcePolicyResponseTypeDef(TypedDict):
    PolicyInJson: str
    PolicyHash: str
    CreateTime: datetime
    UpdateTime: datetime
    ResponseMetadata: ResponseMetadataTypeDef


class GetSchemaByDefinitionResponseTypeDef(TypedDict):
    SchemaVersionId: str
    SchemaArn: str
    DataFormat: DataFormatType
    Status: SchemaVersionStatusType
    CreatedTime: str
    ResponseMetadata: ResponseMetadataTypeDef


class GetSchemaResponseTypeDef(TypedDict):
    RegistryName: str
    RegistryArn: str
    SchemaName: str
    SchemaArn: str
    Description: str
    DataFormat: DataFormatType
    Compatibility: CompatibilityType
    SchemaCheckpoint: int
    LatestSchemaVersion: int
    NextSchemaVersion: int
    SchemaStatus: SchemaStatusType
    CreatedTime: str
    UpdatedTime: str
    ResponseMetadata: ResponseMetadataTypeDef


class GetSchemaVersionResponseTypeDef(TypedDict):
    SchemaVersionId: str
    SchemaDefinition: str
    DataFormat: DataFormatType
    SchemaArn: str
    VersionNumber: int
    Status: SchemaVersionStatusType
    CreatedTime: str
    ResponseMetadata: ResponseMetadataTypeDef


class GetSchemaVersionsDiffResponseTypeDef(TypedDict):
    Diff: str
    ResponseMetadata: ResponseMetadataTypeDef


class GetSystemLogsForJobRunResponseTypeDef(TypedDict):
    SystemLogsUrl: str
    ResponseMetadata: ResponseMetadataTypeDef


class GetSystemLogsForSessionResponseTypeDef(TypedDict):
    SystemLogsUrl: str
    ResponseMetadata: ResponseMetadataTypeDef


class GetTagsResponseTypeDef(TypedDict):
    Tags: dict[str, str]
    ResponseMetadata: ResponseMetadataTypeDef


class GetWorkflowRunPropertiesResponseTypeDef(TypedDict):
    RunProperties: dict[str, str]
    ResponseMetadata: ResponseMetadataTypeDef


class ListAssetTypesResponseTypeDef(TypedDict):
    Items: list[AssetTypeItemTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class ListBlueprintsResponseTypeDef(TypedDict):
    Blueprints: list[str]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class ListColumnStatisticsTaskRunsResponseTypeDef(TypedDict):
    ColumnStatisticsTaskRunIds: list[str]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class ListCrawlersResponseTypeDef(TypedDict):
    CrawlerNames: list[str]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class ListDevEndpointsResponseTypeDef(TypedDict):
    DevEndpointNames: list[str]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class ListJobsResponseTypeDef(TypedDict):
    JobNames: list[str]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class ListMLTransformsResponseTypeDef(TypedDict):
    TransformIds: list[str]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class ListTriggersResponseTypeDef(TypedDict):
    TriggerNames: list[str]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class ListWorkflowsResponseTypeDef(TypedDict):
    Workflows: list[str]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class PublishDataQualityResultV2ResponseTypeDef(TypedDict):
    ResultId: str
    ResponseMetadata: ResponseMetadataTypeDef


class PutAssetResponseTypeDef(TypedDict):
    Id: str
    Name: str
    Description: str
    AssetTypeId: str
    CreatedAt: datetime
    Forms: dict[str, AssetFormEntryTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef


class PutAttachmentResponseTypeDef(TypedDict):
    AssetId: str
    IterableFormName: str
    ItemId: str
    AttachmentName: str
    Content: str
    FormTypeId: str
    ResponseMetadata: ResponseMetadataTypeDef


class PutFormTypeResponseTypeDef(TypedDict):
    Id: str
    Name: str
    Schema: str
    ResponseMetadata: ResponseMetadataTypeDef


class PutResourcePolicyResponseTypeDef(TypedDict):
    PolicyHash: str
    ResponseMetadata: ResponseMetadataTypeDef


class PutSchemaVersionMetadataResponseTypeDef(TypedDict):
    SchemaArn: str
    SchemaName: str
    RegistryName: str
    LatestVersion: bool
    VersionNumber: int
    SchemaVersionId: str
    MetadataKey: str
    MetadataValue: str
    ResponseMetadata: ResponseMetadataTypeDef


class RegisterConnectionTypeResponseTypeDef(TypedDict):
    ConnectionTypeArn: str
    ResponseMetadata: ResponseMetadataTypeDef


class RegisterSchemaVersionResponseTypeDef(TypedDict):
    SchemaVersionId: str
    VersionNumber: int
    Status: SchemaVersionStatusType
    ResponseMetadata: ResponseMetadataTypeDef


class RemoveSchemaVersionMetadataResponseTypeDef(TypedDict):
    SchemaArn: str
    SchemaName: str
    RegistryName: str
    LatestVersion: bool
    VersionNumber: int
    SchemaVersionId: str
    MetadataKey: str
    MetadataValue: str
    ResponseMetadata: ResponseMetadataTypeDef


class ResumeWorkflowRunResponseTypeDef(TypedDict):
    RunId: str
    NodeIds: list[str]
    ResponseMetadata: ResponseMetadataTypeDef


class RunStatementResponseTypeDef(TypedDict):
    Id: int
    ResponseMetadata: ResponseMetadataTypeDef


class StartBlueprintRunResponseTypeDef(TypedDict):
    RunId: str
    ResponseMetadata: ResponseMetadataTypeDef


class StartColumnStatisticsTaskRunResponseTypeDef(TypedDict):
    ColumnStatisticsTaskRunId: str
    ResponseMetadata: ResponseMetadataTypeDef


class StartDataQualityRuleRecommendationRunResponseTypeDef(TypedDict):
    RunId: str
    ResponseMetadata: ResponseMetadataTypeDef


class StartDataQualityRulesetEvaluationRunResponseTypeDef(TypedDict):
    RunId: str
    ResponseMetadata: ResponseMetadataTypeDef


class StartExportLabelsTaskRunResponseTypeDef(TypedDict):
    TaskRunId: str
    ResponseMetadata: ResponseMetadataTypeDef


class StartImportLabelsTaskRunResponseTypeDef(TypedDict):
    TaskRunId: str
    ResponseMetadata: ResponseMetadataTypeDef


class StartJobRunResponseTypeDef(TypedDict):
    JobRunId: str
    ResponseMetadata: ResponseMetadataTypeDef


class StartJobUpgradeAnalysisResponseTypeDef(TypedDict):
    analysisId: str
    jobName: str
    ResponseMetadata: ResponseMetadataTypeDef


class StartMLEvaluationTaskRunResponseTypeDef(TypedDict):
    TaskRunId: str
    ResponseMetadata: ResponseMetadataTypeDef


class StartMLLabelingSetGenerationTaskRunResponseTypeDef(TypedDict):
    TaskRunId: str
    ResponseMetadata: ResponseMetadataTypeDef


class StartMaterializedViewRefreshTaskRunResponseTypeDef(TypedDict):
    MaterializedViewRefreshTaskRunId: str
    ResponseMetadata: ResponseMetadataTypeDef


class StartTriggerResponseTypeDef(TypedDict):
    Name: str
    ResponseMetadata: ResponseMetadataTypeDef


class StartWorkflowRunResponseTypeDef(TypedDict):
    RunId: str
    ResponseMetadata: ResponseMetadataTypeDef


class StopSessionResponseTypeDef(TypedDict):
    Id: str
    ResponseMetadata: ResponseMetadataTypeDef


class StopTriggerResponseTypeDef(TypedDict):
    Name: str
    ResponseMetadata: ResponseMetadataTypeDef


class UpdateAssetResponseTypeDef(TypedDict):
    Id: str
    Name: str
    Description: str
    UpdatedAt: datetime
    ResponseMetadata: ResponseMetadataTypeDef


class UpdateBlueprintResponseTypeDef(TypedDict):
    Name: str
    ResponseMetadata: ResponseMetadataTypeDef


class UpdateDataQualityRulesetResponseTypeDef(TypedDict):
    Name: str
    Description: str
    Ruleset: str
    ResponseMetadata: ResponseMetadataTypeDef


class UpdateGlossaryResponseTypeDef(TypedDict):
    Id: str
    Name: str
    Description: str
    ResponseMetadata: ResponseMetadataTypeDef


class UpdateGlossaryTermResponseTypeDef(TypedDict):
    Id: str
    GlossaryId: str
    Name: str
    ShortDescription: str
    LongDescription: str
    ResponseMetadata: ResponseMetadataTypeDef


class UpdateJobFromSourceControlResponseTypeDef(TypedDict):
    JobName: str
    ResponseMetadata: ResponseMetadataTypeDef


class UpdateJobResponseTypeDef(TypedDict):
    JobName: str
    ResponseMetadata: ResponseMetadataTypeDef


class UpdateMLTransformResponseTypeDef(TypedDict):
    TransformId: str
    ResponseMetadata: ResponseMetadataTypeDef


class UpdateRegistryResponseTypeDef(TypedDict):
    RegistryName: str
    RegistryArn: str
    ResponseMetadata: ResponseMetadataTypeDef


class UpdateSchemaResponseTypeDef(TypedDict):
    SchemaArn: str
    SchemaName: str
    RegistryName: str
    ResponseMetadata: ResponseMetadataTypeDef


class UpdateSourceControlFromJobResponseTypeDef(TypedDict):
    JobName: str
    ResponseMetadata: ResponseMetadataTypeDef


class UpdateUsageProfileResponseTypeDef(TypedDict):
    Name: str
    ResponseMetadata: ResponseMetadataTypeDef


class UpdateWorkflowResponseTypeDef(TypedDict):
    Name: str
    ResponseMetadata: ResponseMetadataTypeDef


class GetPartitionRequestTypeDef(TypedDict):
    DatabaseName: str
    TableName: str
    PartitionValues: Sequence[str]
    CatalogId: NotRequired[str]
    AuditContext: NotRequired[AuditContextTypeDef]


class GetTableVersionRequestTypeDef(TypedDict):
    DatabaseName: str
    TableName: str
    CatalogId: NotRequired[str]
    VersionId: NotRequired[str]
    AuditContext: NotRequired[AuditContextTypeDef]


class GetTableVersionsRequestTypeDef(TypedDict):
    DatabaseName: str
    TableName: str
    CatalogId: NotRequired[str]
    NextToken: NotRequired[str]
    MaxResults: NotRequired[int]
    AuditContext: NotRequired[AuditContextTypeDef]


class BackfillErrorTypeDef(TypedDict):
    Code: NotRequired[BackfillErrorCodeType]
    Partitions: NotRequired[list[PartitionValueListOutputTypeDef]]


BasicCatalogTargetUnionTypeDef = Union[BasicCatalogTargetTypeDef, BasicCatalogTargetOutputTypeDef]


class BatchDeleteConnectionResponseTypeDef(TypedDict):
    Succeeded: list[str]
    Errors: dict[str, ErrorDetailTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef


BatchGetTableOptimizerErrorTypeDef = TypedDict(
    "BatchGetTableOptimizerErrorTypeDef",
    {
        "error": NotRequired[ErrorDetailTypeDef],
        "catalogId": NotRequired[str],
        "databaseName": NotRequired[str],
        "tableName": NotRequired[str],
        "type": NotRequired[TableOptimizerTypeType],
    },
)


class BatchStopJobRunErrorTypeDef(TypedDict):
    JobName: NotRequired[str]
    JobRunId: NotRequired[str]
    ErrorDetail: NotRequired[ErrorDetailTypeDef]


class BatchUpdatePartitionFailureEntryTypeDef(TypedDict):
    PartitionValueList: NotRequired[list[str]]
    ErrorDetail: NotRequired[ErrorDetailTypeDef]


class ColumnErrorTypeDef(TypedDict):
    ColumnName: NotRequired[str]
    Error: NotRequired[ErrorDetailTypeDef]


class ManagedCrawlerDetailsTypeDef(TypedDict):
    Status: CrawlerProvisioningStatusType
    CrawlerArn: NotRequired[str]
    Error: NotRequired[ErrorDetailTypeDef]


class PartitionErrorTypeDef(TypedDict):
    PartitionValues: NotRequired[list[str]]
    ErrorDetail: NotRequired[ErrorDetailTypeDef]


class TableErrorTypeDef(TypedDict):
    TableName: NotRequired[str]
    ErrorDetail: NotRequired[ErrorDetailTypeDef]


class TableVersionErrorTypeDef(TypedDict):
    TableName: NotRequired[str]
    VersionId: NotRequired[str]
    ErrorDetail: NotRequired[ErrorDetailTypeDef]


class ViewValidationTypeDef(TypedDict):
    Dialect: NotRequired[ViewDialectType]
    DialectVersion: NotRequired[str]
    ViewValidationText: NotRequired[str]
    UpdateTime: NotRequired[datetime]
    State: NotRequired[ResourceStateType]
    Error: NotRequired[ErrorDetailTypeDef]


class BatchGetCustomEntityTypesResponseTypeDef(TypedDict):
    CustomEntityTypes: list[CustomEntityTypeTypeDef]
    CustomEntityTypesNotFound: list[str]
    ResponseMetadata: ResponseMetadataTypeDef


class ListCustomEntityTypesResponseTypeDef(TypedDict):
    CustomEntityTypes: list[CustomEntityTypeTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class BatchGetDevEndpointsResponseTypeDef(TypedDict):
    DevEndpoints: list[DevEndpointTypeDef]
    DevEndpointsNotFound: list[str]
    ResponseMetadata: ResponseMetadataTypeDef


class GetDevEndpointResponseTypeDef(TypedDict):
    DevEndpoint: DevEndpointTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


class GetDevEndpointsResponseTypeDef(TypedDict):
    DevEndpoints: list[DevEndpointTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class BatchGetTableOptimizerRequestTypeDef(TypedDict):
    Entries: Sequence[BatchGetTableOptimizerEntryTypeDef]


class BatchPutDataQualityStatisticAnnotationRequestTypeDef(TypedDict):
    InclusionAnnotations: Sequence[DatapointInclusionAnnotationTypeDef]
    ClientToken: NotRequired[str]


class FilterOverridesOutputTypeDef(TypedDict):
    FieldName: NotRequired[str]
    OperatorMappings: NotRequired[dict[str, str]]
    BetweenConfiguration: NotRequired[BetweenConfigurationTypeDef]
    DateTimeFormat: NotRequired[str]


class FilterOverridesTypeDef(TypedDict):
    FieldName: NotRequired[str]
    OperatorMappings: NotRequired[Mapping[str, str]]
    BetweenConfiguration: NotRequired[BetweenConfigurationTypeDef]
    DateTimeFormat: NotRequired[str]


class DecimalNumberTypeDef(TypedDict):
    UnscaledValue: BlobTypeDef
    Scale: int


class GetBlueprintRunResponseTypeDef(TypedDict):
    BlueprintRun: BlueprintRunTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


class GetBlueprintRunsResponseTypeDef(TypedDict):
    BlueprintRuns: list[BlueprintRunTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class BlueprintTypeDef(TypedDict):
    Name: NotRequired[str]
    Description: NotRequired[str]
    CreatedOn: NotRequired[datetime]
    LastModifiedOn: NotRequired[datetime]
    ParameterSpec: NotRequired[str]
    BlueprintLocation: NotRequired[str]
    BlueprintServiceLocation: NotRequired[str]
    Status: NotRequired[BlueprintStatusType]
    ErrorMessage: NotRequired[str]
    LastActiveDefinition: NotRequired[LastActiveDefinitionTypeDef]


class GetCatalogDiscoveryOutputTypeDef(TypedDict):
    Mode: CatalogDiscoveryModeType
    Errors: list[CatalogDiscoveryErrorTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef


class PutCatalogDiscoveryOutputTypeDef(TypedDict):
    Mode: CatalogDiscoveryModeType
    Errors: list[CatalogDiscoveryErrorTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef


class GetCatalogImportStatusResponseTypeDef(TypedDict):
    ImportStatus: CatalogImportStatusTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


class CatalogKafkaSourceOutputTypeDef(TypedDict):
    Name: str
    Table: str
    Database: str
    WindowSize: NotRequired[int]
    DetectSchema: NotRequired[bool]
    StreamingOptions: NotRequired[KafkaStreamingSourceOptionsOutputTypeDef]
    DataPreviewOptions: NotRequired[StreamingDataPreviewOptionsTypeDef]


class DirectKafkaSourceOutputTypeDef(TypedDict):
    Name: str
    StreamingOptions: NotRequired[KafkaStreamingSourceOptionsOutputTypeDef]
    WindowSize: NotRequired[int]
    DetectSchema: NotRequired[bool]
    DataPreviewOptions: NotRequired[StreamingDataPreviewOptionsTypeDef]


class CatalogKinesisSourceOutputTypeDef(TypedDict):
    Name: str
    Table: str
    Database: str
    WindowSize: NotRequired[int]
    DetectSchema: NotRequired[bool]
    StreamingOptions: NotRequired[KinesisStreamingSourceOptionsOutputTypeDef]
    DataPreviewOptions: NotRequired[StreamingDataPreviewOptionsTypeDef]


class DirectKinesisSourceOutputTypeDef(TypedDict):
    Name: str
    WindowSize: NotRequired[int]
    DetectSchema: NotRequired[bool]
    StreamingOptions: NotRequired[KinesisStreamingSourceOptionsOutputTypeDef]
    DataPreviewOptions: NotRequired[StreamingDataPreviewOptionsTypeDef]


class CatalogPropertiesOutputTypeDef(TypedDict):
    DataLakeAccessProperties: NotRequired[DataLakeAccessPropertiesOutputTypeDef]
    IcebergOptimizationProperties: NotRequired[IcebergOptimizationPropertiesOutputTypeDef]
    CustomProperties: NotRequired[dict[str, str]]


class CatalogPropertiesTypeDef(TypedDict):
    DataLakeAccessProperties: NotRequired[DataLakeAccessPropertiesTypeDef]
    IcebergOptimizationProperties: NotRequired[IcebergOptimizationPropertiesTypeDef]
    CustomProperties: NotRequired[Mapping[str, str]]


class GovernedCatalogTargetOutputTypeDef(TypedDict):
    Name: str
    Inputs: list[str]
    Table: str
    Database: str
    PartitionKeys: NotRequired[list[list[str]]]
    SchemaChangePolicy: NotRequired[CatalogSchemaChangePolicyTypeDef]


class GovernedCatalogTargetTypeDef(TypedDict):
    Name: str
    Inputs: Sequence[str]
    Table: str
    Database: str
    PartitionKeys: NotRequired[Sequence[Sequence[str]]]
    SchemaChangePolicy: NotRequired[CatalogSchemaChangePolicyTypeDef]


class S3CatalogTargetOutputTypeDef(TypedDict):
    Name: str
    Inputs: list[str]
    Table: str
    Database: str
    PartitionKeys: NotRequired[list[list[str]]]
    SchemaChangePolicy: NotRequired[CatalogSchemaChangePolicyTypeDef]
    AutoDataQuality: NotRequired[AutoDataQualityTypeDef]


class S3CatalogTargetTypeDef(TypedDict):
    Name: str
    Inputs: Sequence[str]
    Table: str
    Database: str
    PartitionKeys: NotRequired[Sequence[Sequence[str]]]
    SchemaChangePolicy: NotRequired[CatalogSchemaChangePolicyTypeDef]
    AutoDataQuality: NotRequired[AutoDataQualityTypeDef]


class S3IcebergCatalogTargetOutputTypeDef(TypedDict):
    Name: str
    Inputs: list[str]
    Table: str
    Database: str
    PartitionKeys: NotRequired[list[list[str]]]
    AdditionalOptions: NotRequired[dict[str, str]]
    SchemaChangePolicy: NotRequired[CatalogSchemaChangePolicyTypeDef]
    AutoDataQuality: NotRequired[AutoDataQualityTypeDef]


class S3IcebergCatalogTargetTypeDef(TypedDict):
    Name: str
    Inputs: Sequence[str]
    Table: str
    Database: str
    PartitionKeys: NotRequired[Sequence[Sequence[str]]]
    AdditionalOptions: NotRequired[Mapping[str, str]]
    SchemaChangePolicy: NotRequired[CatalogSchemaChangePolicyTypeDef]
    AutoDataQuality: NotRequired[AutoDataQualityTypeDef]


class DataQualityRuleResultsOptionsTypeDef(TypedDict):
    WriteDataQualityRuleResultsEnabled: NotRequired[bool]
    CatalogTableConfig: NotRequired[CatalogTableConfigOptionsTypeDef]


class DistributionResultsOptionsTypeDef(TypedDict):
    WriteDistributionResultsEnabled: NotRequired[bool]
    CatalogTableConfig: NotRequired[CatalogTableConfigOptionsTypeDef]


class ObservationResultsOptionsTypeDef(TypedDict):
    WriteObservationResultsEnabled: NotRequired[bool]
    CatalogTableConfig: NotRequired[CatalogTableConfigOptionsTypeDef]


class RowLevelResultsOptionsTypeDef(TypedDict):
    MaxRowsToWrite: NotRequired[int]
    ResultType: NotRequired[ResultTypeEnumType]
    CatalogTableConfig: NotRequired[CatalogTableConfigOptionsTypeDef]


class ClassifierTypeDef(TypedDict):
    GrokClassifier: NotRequired[GrokClassifierTypeDef]
    XMLClassifier: NotRequired[XMLClassifierTypeDef]
    JsonClassifier: NotRequired[JsonClassifierTypeDef]
    CsvClassifier: NotRequired[CsvClassifierTypeDef]


class CodeGenNodeOutputTypeDef(TypedDict):
    Id: str
    NodeType: str
    Args: list[CodeGenNodeArgTypeDef]
    LineNumber: NotRequired[int]


class CodeGenNodeTypeDef(TypedDict):
    Id: str
    NodeType: str
    Args: Sequence[CodeGenNodeArgTypeDef]
    LineNumber: NotRequired[int]


class LocationTypeDef(TypedDict):
    Jdbc: NotRequired[Sequence[CodeGenNodeArgTypeDef]]
    S3: NotRequired[Sequence[CodeGenNodeArgTypeDef]]
    DynamoDB: NotRequired[Sequence[CodeGenNodeArgTypeDef]]


class GetColumnStatisticsTaskRunResponseTypeDef(TypedDict):
    ColumnStatisticsTaskRun: ColumnStatisticsTaskRunTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


class GetColumnStatisticsTaskRunsResponseTypeDef(TypedDict):
    ColumnStatisticsTaskRuns: list[ColumnStatisticsTaskRunTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class ColumnStatisticsTaskSettingsTypeDef(TypedDict):
    DatabaseName: NotRequired[str]
    TableName: NotRequired[str]
    Schedule: NotRequired[ScheduleTypeDef]
    ColumnNameList: NotRequired[list[str]]
    CatalogID: NotRequired[str]
    Role: NotRequired[str]
    SampleSize: NotRequired[float]
    SecurityConfiguration: NotRequired[str]
    ScheduleType: NotRequired[ScheduleTypeType]
    SettingSource: NotRequired[SettingSourceType]
    LastExecutionAttempt: NotRequired[ExecutionAttemptTypeDef]


class DateColumnStatisticsDataTypeDef(TypedDict):
    NumberOfNulls: int
    NumberOfDistinctValues: int
    MinimumValue: NotRequired[TimestampTypeDef]
    MaximumValue: NotRequired[TimestampTypeDef]


class GetTableRequestTypeDef(TypedDict):
    DatabaseName: str
    Name: str
    CatalogId: NotRequired[str]
    TransactionId: NotRequired[str]
    QueryAsOfTime: NotRequired[TimestampTypeDef]
    AuditContext: NotRequired[AuditContextTypeDef]
    IncludeStatusDetails: NotRequired[bool]
    AttributesToGet: NotRequired[Sequence[TableAttributesType]]


class GetTablesRequestTypeDef(TypedDict):
    DatabaseName: str
    CatalogId: NotRequired[str]
    Expression: NotRequired[str]
    NextToken: NotRequired[str]
    MaxResults: NotRequired[int]
    TransactionId: NotRequired[str]
    QueryAsOfTime: NotRequired[TimestampTypeDef]
    AuditContext: NotRequired[AuditContextTypeDef]
    ResourceShareType: NotRequired[TableResourceShareTypeType]
    IncludeStatusDetails: NotRequired[bool]
    AttributesToGet: NotRequired[Sequence[TableAttributesType]]


class KafkaStreamingSourceOptionsTypeDef(TypedDict):
    BootstrapServers: NotRequired[str]
    SecurityProtocol: NotRequired[str]
    ConnectionName: NotRequired[str]
    TopicName: NotRequired[str]
    Assign: NotRequired[str]
    SubscribePattern: NotRequired[str]
    Classification: NotRequired[str]
    Delimiter: NotRequired[str]
    StartingOffsets: NotRequired[str]
    EndingOffsets: NotRequired[str]
    PollTimeoutMs: NotRequired[int]
    NumRetries: NotRequired[int]
    RetryIntervalMs: NotRequired[int]
    MaxOffsetsPerTrigger: NotRequired[int]
    MinPartitions: NotRequired[int]
    IncludeHeaders: NotRequired[bool]
    AddRecordTimestamp: NotRequired[str]
    EmitConsumerLagMetrics: NotRequired[str]
    StartingTimestamp: NotRequired[TimestampTypeDef]


class KinesisStreamingSourceOptionsTypeDef(TypedDict):
    EndpointUrl: NotRequired[str]
    StreamName: NotRequired[str]
    Classification: NotRequired[str]
    Delimiter: NotRequired[str]
    StartingPosition: NotRequired[StartingPositionType]
    MaxFetchTimeInMs: NotRequired[int]
    MaxFetchRecordsPerShard: NotRequired[int]
    MaxRecordPerRead: NotRequired[int]
    AddIdleTimeBetweenReads: NotRequired[bool]
    IdleTimeBetweenReadsInMs: NotRequired[int]
    DescribeShardInterval: NotRequired[int]
    NumRetries: NotRequired[int]
    RetryIntervalMs: NotRequired[int]
    MaxRetryIntervalMs: NotRequired[int]
    AvoidEmptyBatches: NotRequired[bool]
    StreamArn: NotRequired[str]
    RoleArn: NotRequired[str]
    RoleSessionName: NotRequired[str]
    AddRecordTimestamp: NotRequired[str]
    EmitConsumerLagMetrics: NotRequired[str]
    StartingTimestamp: NotRequired[TimestampTypeDef]
    FanoutConsumerARN: NotRequired[str]


class QuerySessionContextTypeDef(TypedDict):
    QueryId: NotRequired[str]
    QueryStartTime: NotRequired[TimestampTypeDef]
    ClusterId: NotRequired[str]
    QueryAuthorizationId: NotRequired[str]
    AdditionalContext: NotRequired[Mapping[str, str]]


class ResourceUriTypeDef(TypedDict):
    ResourceType: NotRequired[ResourceTypeType]
    Uri: NotRequired[str]
    LastModified: NotRequired[TimestampTypeDef]


class TaskRunFilterCriteriaTypeDef(TypedDict):
    TaskRunType: NotRequired[TaskTypeType]
    Status: NotRequired[TaskStatusTypeType]
    StartedBefore: NotRequired[TimestampTypeDef]
    StartedAfter: NotRequired[TimestampTypeDef]


class TimestampFilterTypeDef(TypedDict):
    RecordedBefore: NotRequired[TimestampTypeDef]
    RecordedAfter: NotRequired[TimestampTypeDef]


class TimestampedInclusionAnnotationTypeDef(TypedDict):
    Value: NotRequired[InclusionAnnotationValueType]
    LastModifiedOn: NotRequired[TimestampTypeDef]


ColumnUnionTypeDef = Union[ColumnTypeDef, ColumnOutputTypeDef]


class CompactionConfigurationTypeDef(TypedDict):
    icebergConfiguration: NotRequired[IcebergCompactionConfigurationTypeDef]


class CompactionMetricsTypeDef(TypedDict):
    IcebergMetrics: NotRequired[IcebergCompactionMetricsTypeDef]


class PredicateOutputTypeDef(TypedDict):
    Logical: NotRequired[LogicalType]
    Conditions: NotRequired[list[ConditionTypeDef]]


class PredicateTypeDef(TypedDict):
    Logical: NotRequired[LogicalType]
    Conditions: NotRequired[Sequence[ConditionTypeDef]]


class ProfileConfigurationOutputTypeDef(TypedDict):
    SessionConfiguration: NotRequired[dict[str, ConfigurationObjectOutputTypeDef]]
    JobConfiguration: NotRequired[dict[str, ConfigurationObjectOutputTypeDef]]


class ProfileConfigurationTypeDef(TypedDict):
    SessionConfiguration: NotRequired[Mapping[str, ConfigurationObjectTypeDef]]
    JobConfiguration: NotRequired[Mapping[str, ConfigurationObjectTypeDef]]


class FindMatchesMetricsTypeDef(TypedDict):
    AreaUnderPRCurve: NotRequired[float]
    Precision: NotRequired[float]
    Recall: NotRequired[float]
    F1: NotRequired[float]
    ConfusionMatrix: NotRequired[ConfusionMatrixTypeDef]
    ColumnImportances: NotRequired[list[ColumnImportanceTypeDef]]


class ConnectionTypeBriefTypeDef(TypedDict):
    ConnectionType: NotRequired[ConnectionTypeType]
    DisplayName: NotRequired[str]
    Vendor: NotRequired[str]
    Description: NotRequired[str]
    Categories: NotRequired[list[str]]
    Capabilities: NotRequired[CapabilitiesTypeDef]
    LogoUrl: NotRequired[str]
    ConnectionTypeVariants: NotRequired[list[ConnectionTypeVariantTypeDef]]


ConnectionsListUnionTypeDef = Union[ConnectionsListTypeDef, ConnectionsListOutputTypeDef]
ConnectorDataTargetUnionTypeDef = Union[
    ConnectorDataTargetTypeDef, ConnectorDataTargetOutputTypeDef
]
ConnectorPropertyUnionTypeDef = Union[ConnectorPropertyTypeDef, ConnectorPropertyOutputTypeDef]


class CrawlerNodeDetailsTypeDef(TypedDict):
    Crawls: NotRequired[list[CrawlTypeDef]]


class ListCrawlsResponseTypeDef(TypedDict):
    Crawls: list[CrawlerHistoryTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class GetCrawlerMetricsResponseTypeDef(TypedDict):
    CrawlerMetricsList: list[CrawlerMetricsTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class CrawlerTargetsOutputTypeDef(TypedDict):
    S3Targets: NotRequired[list[S3TargetOutputTypeDef]]
    JdbcTargets: NotRequired[list[JdbcTargetOutputTypeDef]]
    MongoDBTargets: NotRequired[list[MongoDBTargetTypeDef]]
    DynamoDBTargets: NotRequired[list[DynamoDBTargetTypeDef]]
    CatalogTargets: NotRequired[list[CatalogTargetOutputTypeDef]]
    DeltaTargets: NotRequired[list[DeltaTargetOutputTypeDef]]
    IcebergTargets: NotRequired[list[IcebergTargetOutputTypeDef]]
    HudiTargets: NotRequired[list[HudiTargetOutputTypeDef]]
    LineageTargets: NotRequired[list[LineageTargetTypeDef]]


class CrawlerTargetsTypeDef(TypedDict):
    S3Targets: NotRequired[Sequence[S3TargetTypeDef]]
    JdbcTargets: NotRequired[Sequence[JdbcTargetTypeDef]]
    MongoDBTargets: NotRequired[Sequence[MongoDBTargetTypeDef]]
    DynamoDBTargets: NotRequired[Sequence[DynamoDBTargetTypeDef]]
    CatalogTargets: NotRequired[Sequence[CatalogTargetTypeDef]]
    DeltaTargets: NotRequired[Sequence[DeltaTargetTypeDef]]
    IcebergTargets: NotRequired[Sequence[IcebergTargetTypeDef]]
    HudiTargets: NotRequired[Sequence[HudiTargetTypeDef]]
    LineageTargets: NotRequired[Sequence[LineageTargetTypeDef]]


class ListCrawlsRequestTypeDef(TypedDict):
    CrawlerName: str
    MaxResults: NotRequired[int]
    Filters: NotRequired[Sequence[CrawlsFilterTypeDef]]
    NextToken: NotRequired[str]


class CreateClassifierRequestTypeDef(TypedDict):
    GrokClassifier: NotRequired[CreateGrokClassifierRequestTypeDef]
    XMLClassifier: NotRequired[CreateXMLClassifierRequestTypeDef]
    JsonClassifier: NotRequired[CreateJsonClassifierRequestTypeDef]
    CsvClassifier: NotRequired[CreateCsvClassifierRequestTypeDef]


class CreateDataQualityRulesetRequestTypeDef(TypedDict):
    Name: str
    Ruleset: str
    Description: NotRequired[str]
    Tags: NotRequired[Mapping[str, str]]
    TargetTable: NotRequired[DataQualityTargetTableTypeDef]
    DataQualitySecurityConfiguration: NotRequired[str]
    ClientToken: NotRequired[str]


class DataQualityRulesetFilterCriteriaTypeDef(TypedDict):
    Name: NotRequired[str]
    Description: NotRequired[str]
    CreatedBefore: NotRequired[TimestampTypeDef]
    CreatedAfter: NotRequired[TimestampTypeDef]
    LastModifiedBefore: NotRequired[TimestampTypeDef]
    LastModifiedAfter: NotRequired[TimestampTypeDef]
    TargetTable: NotRequired[DataQualityTargetTableTypeDef]


class DataQualityRulesetListDetailsTypeDef(TypedDict):
    Name: NotRequired[str]
    Description: NotRequired[str]
    CreatedOn: NotRequired[datetime]
    LastModifiedOn: NotRequired[datetime]
    TargetTable: NotRequired[DataQualityTargetTableTypeDef]
    RecommendationRunId: NotRequired[str]
    RuleCount: NotRequired[int]


class GetDataQualityRulesetResponseTypeDef(TypedDict):
    Name: str
    Description: str
    Ruleset: str
    TargetTable: DataQualityTargetTableTypeDef
    CreatedOn: datetime
    LastModifiedOn: datetime
    RecommendationRunId: str
    DataQualitySecurityConfiguration: str
    ResponseMetadata: ResponseMetadataTypeDef


class CreateIntegrationResourcePropertyRequestTypeDef(TypedDict):
    ResourceArn: str
    SourceProcessingProperties: NotRequired[SourceProcessingPropertiesTypeDef]
    TargetProcessingProperties: NotRequired[TargetProcessingPropertiesTypeDef]
    Tags: NotRequired[Sequence[TagTypeDef]]


class CreateIntegrationResourcePropertyResponseTypeDef(TypedDict):
    ResourceArn: str
    ResourcePropertyArn: str
    SourceProcessingProperties: SourceProcessingPropertiesTypeDef
    TargetProcessingProperties: TargetProcessingPropertiesTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


class GetIntegrationResourcePropertyResponseTypeDef(TypedDict):
    ResourceArn: str
    ResourcePropertyArn: str
    SourceProcessingProperties: SourceProcessingPropertiesTypeDef
    TargetProcessingProperties: TargetProcessingPropertiesTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


class IntegrationResourcePropertyTypeDef(TypedDict):
    ResourceArn: str
    ResourcePropertyArn: NotRequired[str]
    SourceProcessingProperties: NotRequired[SourceProcessingPropertiesTypeDef]
    TargetProcessingProperties: NotRequired[TargetProcessingPropertiesTypeDef]


class UpdateIntegrationResourcePropertyRequestTypeDef(TypedDict):
    ResourceArn: str
    SourceProcessingProperties: NotRequired[SourceProcessingPropertiesTypeDef]
    TargetProcessingProperties: NotRequired[TargetProcessingPropertiesTypeDef]


class UpdateIntegrationResourcePropertyResponseTypeDef(TypedDict):
    ResourceArn: str
    ResourcePropertyArn: str
    SourceProcessingProperties: SourceProcessingPropertiesTypeDef
    TargetProcessingProperties: TargetProcessingPropertiesTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


class CreateIntegrationResponseTypeDef(TypedDict):
    SourceArn: str
    TargetArn: str
    IntegrationName: str
    Description: str
    IntegrationArn: str
    KmsKeyId: str
    AdditionalEncryptionContext: dict[str, str]
    Tags: list[TagTypeDef]
    Status: IntegrationStatusType
    CreateTime: datetime
    Errors: list[IntegrationErrorTypeDef]
    DataFilter: str
    IntegrationConfig: IntegrationConfigOutputTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


class DeleteIntegrationResponseTypeDef(TypedDict):
    SourceArn: str
    TargetArn: str
    IntegrationName: str
    Description: str
    IntegrationArn: str
    KmsKeyId: str
    AdditionalEncryptionContext: dict[str, str]
    Tags: list[TagTypeDef]
    Status: IntegrationStatusType
    CreateTime: datetime
    Errors: list[IntegrationErrorTypeDef]
    DataFilter: str
    ResponseMetadata: ResponseMetadataTypeDef


class InboundIntegrationTypeDef(TypedDict):
    SourceArn: str
    TargetArn: str
    IntegrationArn: str
    Status: IntegrationStatusType
    CreateTime: datetime
    IntegrationConfig: NotRequired[IntegrationConfigOutputTypeDef]
    Errors: NotRequired[list[IntegrationErrorTypeDef]]


class IntegrationTypeDef(TypedDict):
    SourceArn: str
    TargetArn: str
    IntegrationName: str
    IntegrationArn: str
    Status: IntegrationStatusType
    CreateTime: datetime
    Description: NotRequired[str]
    KmsKeyId: NotRequired[str]
    AdditionalEncryptionContext: NotRequired[dict[str, str]]
    Tags: NotRequired[list[TagTypeDef]]
    IntegrationConfig: NotRequired[IntegrationConfigOutputTypeDef]
    Errors: NotRequired[list[IntegrationErrorTypeDef]]
    DataFilter: NotRequired[str]


class ModifyIntegrationResponseTypeDef(TypedDict):
    SourceArn: str
    TargetArn: str
    IntegrationName: str
    Description: str
    IntegrationArn: str
    KmsKeyId: str
    AdditionalEncryptionContext: dict[str, str]
    Tags: list[TagTypeDef]
    Status: IntegrationStatusType
    CreateTime: datetime
    Errors: list[IntegrationErrorTypeDef]
    DataFilter: str
    IntegrationConfig: IntegrationConfigOutputTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


class CreatePartitionIndexRequestTypeDef(TypedDict):
    DatabaseName: str
    TableName: str
    PartitionIndex: PartitionIndexTypeDef
    CatalogId: NotRequired[str]


class CreateSchemaInputTypeDef(TypedDict):
    SchemaName: str
    DataFormat: DataFormatType
    RegistryId: NotRequired[RegistryIdTypeDef]
    Compatibility: NotRequired[CompatibilityType]
    Description: NotRequired[str]
    Tags: NotRequired[Mapping[str, str]]
    SchemaDefinition: NotRequired[str]


class DeleteRegistryInputTypeDef(TypedDict):
    RegistryId: RegistryIdTypeDef


class GetRegistryInputTypeDef(TypedDict):
    RegistryId: RegistryIdTypeDef


class ListSchemasInputTypeDef(TypedDict):
    RegistryId: NotRequired[RegistryIdTypeDef]
    MaxResults: NotRequired[int]
    NextToken: NotRequired[str]


class UpdateRegistryInputTypeDef(TypedDict):
    RegistryId: RegistryIdTypeDef
    Description: str


class SessionTypeDef(TypedDict):
    Id: NotRequired[str]
    CreatedOn: NotRequired[datetime]
    Status: NotRequired[SessionStatusType]
    ErrorMessage: NotRequired[str]
    Description: NotRequired[str]
    Role: NotRequired[str]
    Command: NotRequired[SessionCommandTypeDef]
    DefaultArguments: NotRequired[dict[str, str]]
    Connections: NotRequired[ConnectionsListOutputTypeDef]
    Progress: NotRequired[float]
    MaxCapacity: NotRequired[float]
    SecurityConfiguration: NotRequired[str]
    GlueVersion: NotRequired[str]
    NumberOfWorkers: NotRequired[int]
    WorkerType: NotRequired[WorkerTypeType]
    CompletedOn: NotRequired[datetime]
    ExecutionTime: NotRequired[float]
    DPUSeconds: NotRequired[float]
    IdleTimeout: NotRequired[int]
    ProfileName: NotRequired[str]
    SessionType: NotRequired[SessionTypeType]


CredentialBrokerPropertiesUnionTypeDef = Union[
    CredentialBrokerPropertiesTypeDef, CredentialBrokerPropertiesOutputTypeDef
]


class DynamoDBCatalogSourceTypeDef(TypedDict):
    Name: str
    Database: str
    Table: str
    PitrEnabled: NotRequired[bool]
    AdditionalOptions: NotRequired[DDBELTCatalogAdditionalOptionsTypeDef]


class EvaluateDataQualityMultiFrameOutputTypeDef(TypedDict):
    Name: str
    Inputs: list[str]
    Ruleset: str
    AdditionalDataSources: NotRequired[dict[str, str]]
    PublishingOptions: NotRequired[DQResultsPublishingOptionsTypeDef]
    AdditionalOptions: NotRequired[dict[AdditionalOptionKeysType, str]]
    StopJobOnFailureOptions: NotRequired[DQStopJobOnFailureOptionsTypeDef]


class EvaluateDataQualityMultiFrameTypeDef(TypedDict):
    Name: str
    Inputs: Sequence[str]
    Ruleset: str
    AdditionalDataSources: NotRequired[Mapping[str, str]]
    PublishingOptions: NotRequired[DQResultsPublishingOptionsTypeDef]
    AdditionalOptions: NotRequired[Mapping[AdditionalOptionKeysType, str]]
    StopJobOnFailureOptions: NotRequired[DQStopJobOnFailureOptionsTypeDef]


class EvaluateDataQualityOutputTypeDef(TypedDict):
    Name: str
    Inputs: list[str]
    Ruleset: str
    Output: NotRequired[DQTransformOutputType]
    PublishingOptions: NotRequired[DQResultsPublishingOptionsTypeDef]
    StopJobOnFailureOptions: NotRequired[DQStopJobOnFailureOptionsTypeDef]


class EvaluateDataQualityTypeDef(TypedDict):
    Name: str
    Inputs: Sequence[str]
    Ruleset: str
    Output: NotRequired[DQTransformOutputType]
    PublishingOptions: NotRequired[DQResultsPublishingOptionsTypeDef]
    StopJobOnFailureOptions: NotRequired[DQStopJobOnFailureOptionsTypeDef]


class DataCatalogEncryptionSettingsTypeDef(TypedDict):
    EncryptionAtRest: NotRequired[EncryptionAtRestTypeDef]
    ConnectionPasswordEncryption: NotRequired[ConnectionPasswordEncryptionTypeDef]


class PrincipalPermissionsOutputTypeDef(TypedDict):
    Principal: NotRequired[DataLakePrincipalTypeDef]
    Permissions: NotRequired[list[PermissionType]]


class PrincipalPermissionsTypeDef(TypedDict):
    Principal: NotRequired[DataLakePrincipalTypeDef]
    Permissions: NotRequired[Sequence[PermissionType]]


class DataQualityAnalyzerResultOutputTypeDef(TypedDict):
    Name: NotRequired[str]
    Description: NotRequired[str]
    EvaluationMessage: NotRequired[str]
    EvaluatedMetrics: NotRequired[dict[str, float]]
    EvaluatedDistributions: NotRequired[dict[str, DistributionDataOutputTypeDef]]


class DataQualityEvaluationConfigDataSourceOutputTypeDef(TypedDict):
    GlueTables: NotRequired[DataQualityEvaluationConfigGlueTablesOutputTypeDef]


class DataQualityEvaluationConfigDataSourceTypeDef(TypedDict):
    GlueTables: NotRequired[DataQualityEvaluationConfigGlueTablesTypeDef]


class DataQualityEvaluationConfigListDataSourceTypeDef(TypedDict):
    GlueTables: NotRequired[DataQualityEvaluationConfigListGlueTablesTypeDef]


DataQualityGlueTableUnionTypeDef = Union[
    DataQualityGlueTableTypeDef, DataQualityGlueTableOutputTypeDef
]


class MetricBasedObservationOutputTypeDef(TypedDict):
    MetricName: NotRequired[str]
    StatisticId: NotRequired[str]
    MetricValues: NotRequired[DataQualityMetricValuesTypeDef]
    NewRules: NotRequired[list[str]]


class MetricBasedObservationTypeDef(TypedDict):
    MetricName: NotRequired[str]
    StatisticId: NotRequired[str]
    MetricValues: NotRequired[DataQualityMetricValuesTypeDef]
    NewRules: NotRequired[Sequence[str]]


DataQualityRuleResultUnionTypeDef = Union[
    DataQualityRuleResultTypeDef, DataQualityRuleResultOutputTypeDef
]


class DataSourceOutputTypeDef(TypedDict):
    GlueTable: NotRequired[GlueTableOutputTypeDef]
    DataQualityGlueTable: NotRequired[DataQualityGlueTableOutputTypeDef]


class NullValueFieldTypeDef(TypedDict):
    Value: str
    Datatype: DatatypeTypeDef


class DecimalColumnStatisticsDataOutputTypeDef(TypedDict):
    NumberOfNulls: int
    NumberOfDistinctValues: int
    MinimumValue: NotRequired[DecimalNumberOutputTypeDef]
    MaximumValue: NotRequired[DecimalNumberOutputTypeDef]


class DeleteSchemaInputTypeDef(TypedDict):
    SchemaId: SchemaIdTypeDef


class DeleteSchemaVersionsInputTypeDef(TypedDict):
    SchemaId: SchemaIdTypeDef
    Versions: str


class GetSchemaByDefinitionInputTypeDef(TypedDict):
    SchemaId: SchemaIdTypeDef
    SchemaDefinition: str


class GetSchemaInputTypeDef(TypedDict):
    SchemaId: SchemaIdTypeDef


class ListSchemaVersionsInputTypeDef(TypedDict):
    SchemaId: SchemaIdTypeDef
    MaxResults: NotRequired[int]
    NextToken: NotRequired[str]


class RegisterSchemaVersionInputTypeDef(TypedDict):
    SchemaId: SchemaIdTypeDef
    SchemaDefinition: str


class SchemaReferenceTypeDef(TypedDict):
    SchemaId: NotRequired[SchemaIdTypeDef]
    SchemaVersionId: NotRequired[str]
    SchemaVersionNumber: NotRequired[int]


class DescribeEntityRequestPaginateTypeDef(TypedDict):
    ConnectionName: str
    EntityName: str
    CatalogId: NotRequired[str]
    DataStoreApiVersion: NotRequired[str]
    PaginationConfig: NotRequired[PaginatorConfigTypeDef]


class GetClassifiersRequestPaginateTypeDef(TypedDict):
    PaginationConfig: NotRequired[PaginatorConfigTypeDef]


class GetCrawlerMetricsRequestPaginateTypeDef(TypedDict):
    CrawlerNameList: NotRequired[Sequence[str]]
    PaginationConfig: NotRequired[PaginatorConfigTypeDef]


class GetCrawlersRequestPaginateTypeDef(TypedDict):
    PaginationConfig: NotRequired[PaginatorConfigTypeDef]


class GetDatabasesRequestPaginateTypeDef(TypedDict):
    CatalogId: NotRequired[str]
    ResourceShareType: NotRequired[ResourceShareTypeType]
    AttributesToGet: NotRequired[Sequence[DatabaseAttributesType]]
    PaginationConfig: NotRequired[PaginatorConfigTypeDef]


class GetDevEndpointsRequestPaginateTypeDef(TypedDict):
    PaginationConfig: NotRequired[PaginatorConfigTypeDef]


class GetJobRunsRequestPaginateTypeDef(TypedDict):
    JobName: str
    PaginationConfig: NotRequired[PaginatorConfigTypeDef]


class GetJobsRequestPaginateTypeDef(TypedDict):
    PaginationConfig: NotRequired[PaginatorConfigTypeDef]


class GetPartitionIndexesRequestPaginateTypeDef(TypedDict):
    DatabaseName: str
    TableName: str
    CatalogId: NotRequired[str]
    PaginationConfig: NotRequired[PaginatorConfigTypeDef]


class GetResourcePoliciesRequestPaginateTypeDef(TypedDict):
    PaginationConfig: NotRequired[PaginatorConfigTypeDef]


class GetSecurityConfigurationsRequestPaginateTypeDef(TypedDict):
    PaginationConfig: NotRequired[PaginatorConfigTypeDef]


class GetTableVersionsRequestPaginateTypeDef(TypedDict):
    DatabaseName: str
    TableName: str
    CatalogId: NotRequired[str]
    AuditContext: NotRequired[AuditContextTypeDef]
    PaginationConfig: NotRequired[PaginatorConfigTypeDef]


class GetTablesRequestPaginateTypeDef(TypedDict):
    DatabaseName: str
    CatalogId: NotRequired[str]
    Expression: NotRequired[str]
    TransactionId: NotRequired[str]
    QueryAsOfTime: NotRequired[TimestampTypeDef]
    AuditContext: NotRequired[AuditContextTypeDef]
    ResourceShareType: NotRequired[TableResourceShareTypeType]
    IncludeStatusDetails: NotRequired[bool]
    AttributesToGet: NotRequired[Sequence[TableAttributesType]]
    PaginationConfig: NotRequired[PaginatorConfigTypeDef]


class GetTriggersRequestPaginateTypeDef(TypedDict):
    DependentJobName: NotRequired[str]
    PaginationConfig: NotRequired[PaginatorConfigTypeDef]


class GetUserDefinedFunctionsRequestPaginateTypeDef(TypedDict):
    Pattern: str
    CatalogId: NotRequired[str]
    DatabaseName: NotRequired[str]
    FunctionType: NotRequired[FunctionTypeType]
    PaginationConfig: NotRequired[PaginatorConfigTypeDef]


class GetWorkflowRunsRequestPaginateTypeDef(TypedDict):
    Name: str
    IncludeGraph: NotRequired[bool]
    PaginationConfig: NotRequired[PaginatorConfigTypeDef]


class ListAssetTypesRequestPaginateTypeDef(TypedDict):
    PaginationConfig: NotRequired[PaginatorConfigTypeDef]


class ListBlueprintsRequestPaginateTypeDef(TypedDict):
    Tags: NotRequired[Mapping[str, str]]
    PaginationConfig: NotRequired[PaginatorConfigTypeDef]


class ListConnectionTypesRequestPaginateTypeDef(TypedDict):
    PaginationConfig: NotRequired[PaginatorConfigTypeDef]


class ListDataQualityEvaluationConfigsRequestPaginateTypeDef(TypedDict):
    Level: NotRequired[DataQualityEvaluationConfigLevelType]
    PaginationConfig: NotRequired[PaginatorConfigTypeDef]


class ListEntitiesRequestPaginateTypeDef(TypedDict):
    ConnectionName: NotRequired[str]
    CatalogId: NotRequired[str]
    ParentEntityName: NotRequired[str]
    DataStoreApiVersion: NotRequired[str]
    PaginationConfig: NotRequired[PaginatorConfigTypeDef]


class ListFormTypesRequestPaginateTypeDef(TypedDict):
    PaginationConfig: NotRequired[PaginatorConfigTypeDef]


class ListGlossariesRequestPaginateTypeDef(TypedDict):
    PaginationConfig: NotRequired[PaginatorConfigTypeDef]


class ListGlossaryTermsRequestPaginateTypeDef(TypedDict):
    GlossaryIdentifier: str
    PaginationConfig: NotRequired[PaginatorConfigTypeDef]


class ListIterableFormsRequestPaginateTypeDef(TypedDict):
    AssetIdentifier: str
    IterableFormName: str
    PaginationConfig: NotRequired[PaginatorConfigTypeDef]


class ListJobsRequestPaginateTypeDef(TypedDict):
    Tags: NotRequired[Mapping[str, str]]
    PaginationConfig: NotRequired[PaginatorConfigTypeDef]


class ListMaterializedViewRefreshTaskRunsRequestPaginateTypeDef(TypedDict):
    CatalogId: str
    DatabaseName: NotRequired[str]
    TableName: NotRequired[str]
    PaginationConfig: NotRequired[PaginatorConfigTypeDef]


class ListRegistriesInputPaginateTypeDef(TypedDict):
    PaginationConfig: NotRequired[PaginatorConfigTypeDef]


class ListSchemaVersionsInputPaginateTypeDef(TypedDict):
    SchemaId: SchemaIdTypeDef
    PaginationConfig: NotRequired[PaginatorConfigTypeDef]


class ListSchemasInputPaginateTypeDef(TypedDict):
    RegistryId: NotRequired[RegistryIdTypeDef]
    PaginationConfig: NotRequired[PaginatorConfigTypeDef]


ListTableOptimizerRunsRequestPaginateTypeDef = TypedDict(
    "ListTableOptimizerRunsRequestPaginateTypeDef",
    {
        "CatalogId": str,
        "DatabaseName": str,
        "TableName": str,
        "Type": TableOptimizerTypeType,
        "PaginationConfig": NotRequired[PaginatorConfigTypeDef],
    },
)


class ListTriggersRequestPaginateTypeDef(TypedDict):
    DependentJobName: NotRequired[str]
    Tags: NotRequired[Mapping[str, str]]
    PaginationConfig: NotRequired[PaginatorConfigTypeDef]


class ListUsageProfilesRequestPaginateTypeDef(TypedDict):
    PaginationConfig: NotRequired[PaginatorConfigTypeDef]


class ListWorkflowsRequestPaginateTypeDef(TypedDict):
    PaginationConfig: NotRequired[PaginatorConfigTypeDef]


class DescribeEntityResponseTypeDef(TypedDict):
    Fields: list[FieldTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class DescribeIntegrationsRequestTypeDef(TypedDict):
    IntegrationIdentifier: NotRequired[str]
    Marker: NotRequired[str]
    MaxRecords: NotRequired[int]
    Filters: NotRequired[Sequence[IntegrationFilterTypeDef]]


class UpdateDevEndpointRequestTypeDef(TypedDict):
    EndpointName: str
    PublicKey: NotRequired[str]
    AddPublicKeys: NotRequired[Sequence[str]]
    DeletePublicKeys: NotRequired[Sequence[str]]
    CustomLibraries: NotRequired[DevEndpointCustomLibrariesTypeDef]
    UpdateEtlLibraries: NotRequired[bool]
    DeleteArguments: NotRequired[Sequence[str]]
    AddArguments: NotRequired[Mapping[str, str]]


class S3DeltaDirectTargetOutputTypeDef(TypedDict):
    Name: str
    Inputs: list[str]
    Path: str
    Compression: DeltaTargetCompressionTypeType
    Format: TargetFormatType
    PartitionKeys: NotRequired[list[list[str]]]
    NumberTargetPartitions: NotRequired[str]
    AdditionalOptions: NotRequired[dict[str, str]]
    SchemaChangePolicy: NotRequired[DirectSchemaChangePolicyTypeDef]
    AutoDataQuality: NotRequired[AutoDataQualityTypeDef]


class S3DeltaDirectTargetTypeDef(TypedDict):
    Name: str
    Inputs: Sequence[str]
    Path: str
    Compression: DeltaTargetCompressionTypeType
    Format: TargetFormatType
    PartitionKeys: NotRequired[Sequence[Sequence[str]]]
    NumberTargetPartitions: NotRequired[str]
    AdditionalOptions: NotRequired[Mapping[str, str]]
    SchemaChangePolicy: NotRequired[DirectSchemaChangePolicyTypeDef]
    AutoDataQuality: NotRequired[AutoDataQualityTypeDef]


class S3GlueParquetTargetOutputTypeDef(TypedDict):
    Name: str
    Inputs: list[str]
    Path: str
    PartitionKeys: NotRequired[list[list[str]]]
    Compression: NotRequired[ParquetCompressionTypeType]
    NumberTargetPartitions: NotRequired[str]
    SchemaChangePolicy: NotRequired[DirectSchemaChangePolicyTypeDef]
    AutoDataQuality: NotRequired[AutoDataQualityTypeDef]


class S3GlueParquetTargetTypeDef(TypedDict):
    Name: str
    Inputs: Sequence[str]
    Path: str
    PartitionKeys: NotRequired[Sequence[Sequence[str]]]
    Compression: NotRequired[ParquetCompressionTypeType]
    NumberTargetPartitions: NotRequired[str]
    SchemaChangePolicy: NotRequired[DirectSchemaChangePolicyTypeDef]
    AutoDataQuality: NotRequired[AutoDataQualityTypeDef]


class S3HudiDirectTargetOutputTypeDef(TypedDict):
    Name: str
    Inputs: list[str]
    Path: str
    Compression: HudiTargetCompressionTypeType
    Format: TargetFormatType
    AdditionalOptions: dict[str, str]
    NumberTargetPartitions: NotRequired[str]
    PartitionKeys: NotRequired[list[list[str]]]
    SchemaChangePolicy: NotRequired[DirectSchemaChangePolicyTypeDef]
    AutoDataQuality: NotRequired[AutoDataQualityTypeDef]


class S3HudiDirectTargetTypeDef(TypedDict):
    Name: str
    Inputs: Sequence[str]
    Path: str
    Compression: HudiTargetCompressionTypeType
    Format: TargetFormatType
    AdditionalOptions: Mapping[str, str]
    NumberTargetPartitions: NotRequired[str]
    PartitionKeys: NotRequired[Sequence[Sequence[str]]]
    SchemaChangePolicy: NotRequired[DirectSchemaChangePolicyTypeDef]
    AutoDataQuality: NotRequired[AutoDataQualityTypeDef]


DistributionDataUnionTypeDef = Union[DistributionDataTypeDef, DistributionDataOutputTypeDef]
DropDuplicatesUnionTypeDef = Union[DropDuplicatesTypeDef, DropDuplicatesOutputTypeDef]
DropFieldsUnionTypeDef = Union[DropFieldsTypeDef, DropFieldsOutputTypeDef]


class EncryptionConfigurationOutputTypeDef(TypedDict):
    S3Encryption: NotRequired[list[S3EncryptionTypeDef]]
    CloudWatchEncryption: NotRequired[CloudWatchEncryptionTypeDef]
    JobBookmarksEncryption: NotRequired[JobBookmarksEncryptionTypeDef]
    DataQualityEncryption: NotRequired[DataQualityEncryptionTypeDef]


class EncryptionConfigurationTypeDef(TypedDict):
    S3Encryption: NotRequired[Sequence[S3EncryptionTypeDef]]
    CloudWatchEncryption: NotRequired[CloudWatchEncryptionTypeDef]
    JobBookmarksEncryption: NotRequired[JobBookmarksEncryptionTypeDef]
    DataQualityEncryption: NotRequired[DataQualityEncryptionTypeDef]


class ListEntitiesResponseTypeDef(TypedDict):
    Entities: list[EntityTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class SchemaVersionErrorItemTypeDef(TypedDict):
    VersionNumber: NotRequired[int]
    ErrorDetails: NotRequired[ErrorDetailsTypeDef]


class S3TablesConfigurationResultTypeDef(TypedDict):
    TableBucketArn: NotRequired[str]
    EncryptionConfiguration: NotRequired[ExportEncryptionConfigurationTypeDef]


class S3TablesConfigurationTypeDef(TypedDict):
    EncryptionConfiguration: NotRequired[ExportEncryptionConfigurationTypeDef]


class ExtractedParameterTypeDef(TypedDict):
    Key: NotRequired[str]
    DefaultValue: NotRequired[str]
    PropertyLocation: NotRequired[PropertyLocationType]
    Value: NotRequired[ResponseExtractionMappingTypeDef]


FillMissingValuesUnionTypeDef = Union[FillMissingValuesTypeDef, FillMissingValuesOutputTypeDef]


class FilterConfigurationOutputTypeDef(TypedDict):
    FilterMode: FilterModeType
    OperatorMappings: NotRequired[dict[str, str]]
    DateTimeFormat: NotRequired[str]
    StripQuotes: NotRequired[bool]
    BetweenConfiguration: NotRequired[BetweenConfigurationTypeDef]
    FilterStringConfiguration: NotRequired[FilterStringConfigurationTypeDef]


class FilterConfigurationTypeDef(TypedDict):
    FilterMode: FilterModeType
    OperatorMappings: NotRequired[Mapping[str, str]]
    DateTimeFormat: NotRequired[str]
    StripQuotes: NotRequired[bool]
    BetweenConfiguration: NotRequired[BetweenConfigurationTypeDef]
    FilterStringConfiguration: NotRequired[FilterStringConfigurationTypeDef]


class FilterExpressionOutputTypeDef(TypedDict):
    Operation: FilterOperationType
    Values: list[FilterValueOutputTypeDef]
    Negated: NotRequired[bool]


FilterValueUnionTypeDef = Union[FilterValueTypeDef, FilterValueOutputTypeDef]


class TransformParametersTypeDef(TypedDict):
    TransformType: Literal["FIND_MATCHES"]
    FindMatchesParameters: NotRequired[FindMatchesParametersTypeDef]


class ListFormTypesResponseTypeDef(TypedDict):
    Items: list[FormTypeItemTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class GetAssetOutputTypeDef(TypedDict):
    Id: str
    Name: str
    Description: str
    CreatedAt: datetime
    UpdatedAt: datetime
    AssetTypeId: str
    GlossaryTerms: list[str]
    Forms: dict[str, AssetFormEntryTypeDef]
    Attachments: dict[str, AssetFormEntryTypeDef]
    IterableForms: dict[str, IterableFormEntryTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef


class GetConnectionsRequestPaginateTypeDef(TypedDict):
    CatalogId: NotRequired[str]
    Filter: NotRequired[GetConnectionsFilterTypeDef]
    HidePassword: NotRequired[bool]
    PaginationConfig: NotRequired[PaginatorConfigTypeDef]


class GetConnectionsRequestTypeDef(TypedDict):
    CatalogId: NotRequired[str]
    Filter: NotRequired[GetConnectionsFilterTypeDef]
    HidePassword: NotRequired[bool]
    NextToken: NotRequired[str]
    MaxResults: NotRequired[int]


class GetDataQualityModelResultResponseTypeDef(TypedDict):
    CompletedOn: datetime
    Model: list[StatisticModelResultTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef


class GetJobBookmarkResponseTypeDef(TypedDict):
    JobBookmarkEntry: JobBookmarkEntryTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


class ResetJobBookmarkResponseTypeDef(TypedDict):
    JobBookmarkEntry: JobBookmarkEntryTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


class GetLineageNodeResponseTypeDef(TypedDict):
    Id: str
    TypeName: str
    SourceIdentifier: str
    EventTimestamp: datetime
    Name: str
    Description: str
    UpstreamNodes: list[LineageNodeReferenceTypeDef]
    DownstreamNodes: list[LineageNodeReferenceTypeDef]
    FormsOutput: list[LineageFormTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef


class TransformFilterCriteriaTypeDef(TypedDict):
    Name: NotRequired[str]
    TransformType: NotRequired[Literal["FIND_MATCHES"]]
    Status: NotRequired[TransformStatusTypeType]
    GlueVersion: NotRequired[str]
    CreatedBefore: NotRequired[TimestampTypeDef]
    CreatedAfter: NotRequired[TimestampTypeDef]
    LastModifiedBefore: NotRequired[TimestampTypeDef]
    LastModifiedAfter: NotRequired[TimestampTypeDef]
    Schema: NotRequired[Sequence[SchemaColumnTypeDef]]


GetMappingResponseTypeDef = TypedDict(
    "GetMappingResponseTypeDef",
    {
        "Mapping": list[MappingEntryTypeDef],
        "ResponseMetadata": ResponseMetadataTypeDef,
    },
)


class GetMaterializedViewRefreshTaskRunResponseTypeDef(TypedDict):
    MaterializedViewRefreshTaskRun: MaterializedViewRefreshTaskRunTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


class ListMaterializedViewRefreshTaskRunsResponseTypeDef(TypedDict):
    MaterializedViewRefreshTaskRuns: list[MaterializedViewRefreshTaskRunTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class GetPartitionsRequestPaginateTypeDef(TypedDict):
    DatabaseName: str
    TableName: str
    CatalogId: NotRequired[str]
    Expression: NotRequired[str]
    Segment: NotRequired[SegmentTypeDef]
    ExcludeColumnSchema: NotRequired[bool]
    TransactionId: NotRequired[str]
    QueryAsOfTime: NotRequired[TimestampTypeDef]
    AuditContext: NotRequired[AuditContextTypeDef]
    PaginationConfig: NotRequired[PaginatorConfigTypeDef]


class GetPartitionsRequestTypeDef(TypedDict):
    DatabaseName: str
    TableName: str
    CatalogId: NotRequired[str]
    Expression: NotRequired[str]
    NextToken: NotRequired[str]
    Segment: NotRequired[SegmentTypeDef]
    MaxResults: NotRequired[int]
    ExcludeColumnSchema: NotRequired[bool]
    TransactionId: NotRequired[str]
    QueryAsOfTime: NotRequired[TimestampTypeDef]
    AuditContext: NotRequired[AuditContextTypeDef]


class GetResourcePoliciesResponseTypeDef(TypedDict):
    GetResourcePoliciesResponseList: list[GluePolicyTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class GetSchemaVersionInputTypeDef(TypedDict):
    SchemaId: NotRequired[SchemaIdTypeDef]
    SchemaVersionId: NotRequired[str]
    SchemaVersionNumber: NotRequired[SchemaVersionNumberTypeDef]


class GetSchemaVersionsDiffInputTypeDef(TypedDict):
    SchemaId: SchemaIdTypeDef
    FirstSchemaVersionNumber: SchemaVersionNumberTypeDef
    SecondSchemaVersionNumber: SchemaVersionNumberTypeDef
    SchemaDiffType: Literal["SYNTAX_DIFF"]


class UpdateSchemaInputTypeDef(TypedDict):
    SchemaId: SchemaIdTypeDef
    SchemaVersionNumber: NotRequired[SchemaVersionNumberTypeDef]
    Compatibility: NotRequired[CompatibilityType]
    Description: NotRequired[str]


class GetSessionEndpointResponseTypeDef(TypedDict):
    SparkConnect: SessionEndpointTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


class GetSystemTableResponseTypeDef(TypedDict):
    SystemTableType: str
    Status: str
    TableArn: str
    StatusDetails: str
    EncryptionConfiguration: SystemTableEncryptionConfigurationTypeDef
    AdditionalConfiguration: dict[str, str]
    ResponseMetadata: ResponseMetadataTypeDef


class UpdateSystemTableRequestTypeDef(TypedDict):
    SystemTableType: str
    Action: str
    EncryptionConfiguration: NotRequired[SystemTableEncryptionConfigurationTypeDef]
    AdditionalConfiguration: NotRequired[Mapping[str, str]]


class ListGlossariesResponseTypeDef(TypedDict):
    Items: list[GlossaryItemTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class ListGlossaryTermsResponseTypeDef(TypedDict):
    Items: list[GlossaryTermItemTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class GlueSchemaOutputTypeDef(TypedDict):
    Columns: NotRequired[list[GlueStudioSchemaColumnTypeDef]]


class GlueSchemaTypeDef(TypedDict):
    Columns: NotRequired[Sequence[GlueStudioSchemaColumnTypeDef]]


GlueTableUnionTypeDef = Union[GlueTableTypeDef, GlueTableOutputTypeDef]


class GovernedCatalogSourceTypeDef(TypedDict):
    Name: str
    Database: str
    Table: str
    PartitionPredicate: NotRequired[str]
    AdditionalOptions: NotRequired[S3SourceAdditionalOptionsTypeDef]


class S3CatalogSourceTypeDef(TypedDict):
    Name: str
    Database: str
    Table: str
    PartitionPredicate: NotRequired[str]
    AdditionalOptions: NotRequired[S3SourceAdditionalOptionsTypeDef]


class OrphanFileDeletionConfigurationTypeDef(TypedDict):
    icebergConfiguration: NotRequired[IcebergOrphanFileDeletionConfigurationTypeDef]


class OrphanFileDeletionMetricsTypeDef(TypedDict):
    IcebergMetrics: NotRequired[IcebergOrphanFileDeletionMetricsTypeDef]


class IcebergPartitionSpecOutputTypeDef(TypedDict):
    Fields: list[IcebergPartitionFieldTypeDef]
    SpecId: NotRequired[int]


class IcebergPartitionSpecTypeDef(TypedDict):
    Fields: Sequence[IcebergPartitionFieldTypeDef]
    SpecId: NotRequired[int]


class RetentionConfigurationTypeDef(TypedDict):
    icebergConfiguration: NotRequired[IcebergRetentionConfigurationTypeDef]


class RetentionMetricsTypeDef(TypedDict):
    IcebergMetrics: NotRequired[IcebergRetentionMetricsTypeDef]


IcebergSchemaOutputTypeDef = TypedDict(
    "IcebergSchemaOutputTypeDef",
    {
        "Fields": list[IcebergStructFieldOutputTypeDef],
        "SchemaId": NotRequired[int],
        "IdentifierFieldIds": NotRequired[list[int]],
        "Type": NotRequired[Literal["struct"]],
    },
)


class IcebergSortOrderOutputTypeDef(TypedDict):
    OrderId: int
    Fields: list[IcebergSortFieldTypeDef]


class IcebergSortOrderTypeDef(TypedDict):
    OrderId: int
    Fields: Sequence[IcebergSortFieldTypeDef]


IcebergStructFieldUnionTypeDef = Union[IcebergStructFieldTypeDef, IcebergStructFieldOutputTypeDef]
IntegrationConfigUnionTypeDef = Union[IntegrationConfigTypeDef, IntegrationConfigOutputTypeDef]


class TargetTableConfigOutputTypeDef(TypedDict):
    UnnestSpec: NotRequired[UnnestSpecType]
    PartitionSpec: NotRequired[list[IntegrationPartitionTypeDef]]
    TargetTableName: NotRequired[str]
    IntegrationArn: NotRequired[str]


class TargetTableConfigTypeDef(TypedDict):
    UnnestSpec: NotRequired[UnnestSpecType]
    PartitionSpec: NotRequired[Sequence[IntegrationPartitionTypeDef]]
    TargetTableName: NotRequired[str]
    IntegrationArn: NotRequired[str]


class ListIntegrationResourcePropertiesRequestTypeDef(TypedDict):
    Marker: NotRequired[str]
    Filters: NotRequired[Sequence[IntegrationResourcePropertyFilterTypeDef]]
    MaxRecords: NotRequired[int]


class ListIntegrationTablePropertiesRequestTypeDef(TypedDict):
    Marker: NotRequired[str]
    Filters: NotRequired[Sequence[IntegrationTablePropertiesFilterTypeDef]]
    MaxRecords: NotRequired[int]


class ListIterableFormsResponseTypeDef(TypedDict):
    Items: list[IterableFormListItemTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


JDBCConnectorOptionsUnionTypeDef = Union[
    JDBCConnectorOptionsTypeDef, JDBCConnectorOptionsOutputTypeDef
]


class JobRunTypeDef(TypedDict):
    Id: NotRequired[str]
    Attempt: NotRequired[int]
    PreviousRunId: NotRequired[str]
    TriggerName: NotRequired[str]
    JobName: NotRequired[str]
    JobMode: NotRequired[JobModeType]
    JobRunQueuingEnabled: NotRequired[bool]
    StartedOn: NotRequired[datetime]
    LastModifiedOn: NotRequired[datetime]
    CompletedOn: NotRequired[datetime]
    JobRunState: NotRequired[JobRunStateType]
    Arguments: NotRequired[dict[str, str]]
    ErrorMessage: NotRequired[str]
    PredecessorRuns: NotRequired[list[PredecessorTypeDef]]
    AllocatedCapacity: NotRequired[int]
    ExecutionTime: NotRequired[int]
    Timeout: NotRequired[int]
    MaxCapacity: NotRequired[float]
    WorkerType: NotRequired[WorkerTypeType]
    NumberOfWorkers: NotRequired[int]
    SecurityConfiguration: NotRequired[str]
    LogGroupName: NotRequired[str]
    NotificationProperty: NotRequired[NotificationPropertyTypeDef]
    GlueVersion: NotRequired[str]
    DPUSeconds: NotRequired[float]
    ExecutionClass: NotRequired[ExecutionClassType]
    MaintenanceWindow: NotRequired[str]
    ProfileName: NotRequired[str]
    StateDetail: NotRequired[str]
    ExecutionRoleSessionPolicy: NotRequired[str]


class JoinOutputTypeDef(TypedDict):
    Name: str
    Inputs: list[str]
    JoinType: JoinTypeType
    Columns: list[JoinColumnOutputTypeDef]


JoinColumnUnionTypeDef = Union[JoinColumnTypeDef, JoinColumnOutputTypeDef]


class TaskRunPropertiesTypeDef(TypedDict):
    TaskType: NotRequired[TaskTypeType]
    ImportLabelsTaskRunProperties: NotRequired[ImportLabelsTaskRunPropertiesTypeDef]
    ExportLabelsTaskRunProperties: NotRequired[ExportLabelsTaskRunPropertiesTypeDef]
    LabelingSetGenerationTaskRunProperties: NotRequired[
        LabelingSetGenerationTaskRunPropertiesTypeDef
    ]
    FindMatchesTaskRunProperties: NotRequired[FindMatchesTaskRunPropertiesTypeDef]


class ListRegistriesResponseTypeDef(TypedDict):
    Registries: list[RegistryListItemTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class ListSchemaVersionsResponseTypeDef(TypedDict):
    Schemas: list[SchemaVersionListItemTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class ListSchemasResponseTypeDef(TypedDict):
    Schemas: list[SchemaListItemTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class ListUsageProfilesResponseTypeDef(TypedDict):
    Profiles: list[UsageProfileDefinitionTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class TransformEncryptionTypeDef(TypedDict):
    MlUserDataEncryption: NotRequired[MLUserDataEncryptionTypeDef]
    TaskRunSecurityConfigurationName: NotRequired[str]


MappingUnionTypeDef = Union[MappingTypeDef, MappingOutputTypeDef]
MergeUnionTypeDef = Union[MergeTypeDef, MergeOutputTypeDef]


class MetadataInfoTypeDef(TypedDict):
    MetadataValue: NotRequired[str]
    CreatedTime: NotRequired[str]
    OtherMetadataValueList: NotRequired[list[OtherMetadataValueListItemTypeDef]]


class PutSchemaVersionMetadataInputTypeDef(TypedDict):
    MetadataKeyValue: MetadataKeyValuePairTypeDef
    SchemaId: NotRequired[SchemaIdTypeDef]
    SchemaVersionNumber: NotRequired[SchemaVersionNumberTypeDef]
    SchemaVersionId: NotRequired[str]


class QuerySchemaVersionMetadataInputTypeDef(TypedDict):
    SchemaId: NotRequired[SchemaIdTypeDef]
    SchemaVersionNumber: NotRequired[SchemaVersionNumberTypeDef]
    SchemaVersionId: NotRequired[str]
    MetadataList: NotRequired[Sequence[MetadataKeyValuePairTypeDef]]
    MaxResults: NotRequired[int]
    NextToken: NotRequired[str]


class RemoveSchemaVersionMetadataInputTypeDef(TypedDict):
    MetadataKeyValue: MetadataKeyValuePairTypeDef
    SchemaId: NotRequired[SchemaIdTypeDef]
    SchemaVersionNumber: NotRequired[SchemaVersionNumberTypeDef]
    SchemaVersionId: NotRequired[str]


MicrosoftSQLServerCatalogTargetUnionTypeDef = Union[
    MicrosoftSQLServerCatalogTargetTypeDef, MicrosoftSQLServerCatalogTargetOutputTypeDef
]
MySQLCatalogTargetUnionTypeDef = Union[MySQLCatalogTargetTypeDef, MySQLCatalogTargetOutputTypeDef]


class OAuth2PropertiesTypeDef(TypedDict):
    OAuth2GrantType: NotRequired[OAuth2GrantTypeType]
    OAuth2ClientApplication: NotRequired[OAuth2ClientApplicationTypeDef]
    TokenUrl: NotRequired[str]
    TokenUrlParametersMap: NotRequired[dict[str, str]]


class OAuth2PropertiesInputTypeDef(TypedDict):
    OAuth2GrantType: NotRequired[OAuth2GrantTypeType]
    OAuth2ClientApplication: NotRequired[OAuth2ClientApplicationTypeDef]
    TokenUrl: NotRequired[str]
    TokenUrlParametersMap: NotRequired[Mapping[str, str]]
    AuthorizationCodeProperties: NotRequired[AuthorizationCodePropertiesTypeDef]
    OAuth2Credentials: NotRequired[OAuth2CredentialsTypeDef]


OracleSQLCatalogTargetUnionTypeDef = Union[
    OracleSQLCatalogTargetTypeDef, OracleSQLCatalogTargetOutputTypeDef
]
PIIDetectionUnionTypeDef = Union[PIIDetectionTypeDef, PIIDetectionOutputTypeDef]
PartitionValueListUnionTypeDef = Union[PartitionValueListTypeDef, PartitionValueListOutputTypeDef]
PhysicalConnectionRequirementsUnionTypeDef = Union[
    PhysicalConnectionRequirementsTypeDef, PhysicalConnectionRequirementsOutputTypeDef
]
PostgreSQLCatalogTargetUnionTypeDef = Union[
    PostgreSQLCatalogTargetTypeDef, PostgreSQLCatalogTargetOutputTypeDef
]


class RecipeStepOutputTypeDef(TypedDict):
    Action: RecipeActionOutputTypeDef
    ConditionExpressions: NotRequired[list[ConditionExpressionTypeDef]]


RecipeActionUnionTypeDef = Union[RecipeActionTypeDef, RecipeActionOutputTypeDef]


class RedshiftTargetOutputTypeDef(TypedDict):
    Name: str
    Inputs: list[str]
    Database: str
    Table: str
    RedshiftTmpDir: NotRequired[str]
    TmpDirIAMRole: NotRequired[str]
    UpsertRedshiftOptions: NotRequired[UpsertRedshiftTargetOptionsOutputTypeDef]


RenameFieldUnionTypeDef = Union[RenameFieldTypeDef, RenameFieldOutputTypeDef]


class UserDefinedFunctionTypeDef(TypedDict):
    FunctionName: NotRequired[str]
    DatabaseName: NotRequired[str]
    ClassName: NotRequired[str]
    OwnerName: NotRequired[str]
    FunctionType: NotRequired[FunctionTypeType]
    OwnerType: NotRequired[PrincipalTypeType]
    CreateTime: NotRequired[datetime]
    ResourceUris: NotRequired[list[ResourceUriOutputTypeDef]]
    ArtifactLocation: NotRequired[str]
    GovernanceMode: NotRequired[GovernanceModeType]
    CatalogId: NotRequired[str]


class SearchAssetsOutputTypeDef(TypedDict):
    Items: list[SearchResultItemTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class SearchAttributeFilterTypeDef(TypedDict):
    Attribute: str
    Comparator: NotRequired[SearchFilterComparatorType]
    Value: NotRequired[SearchFilterValueTypeDef]


class SearchMapFilterTypeDef(TypedDict):
    Attribute: str
    Key: str
    Value: SearchMapFilterValueTypeDef


class SearchTablesRequestTypeDef(TypedDict):
    CatalogId: NotRequired[str]
    NextToken: NotRequired[str]
    Filters: NotRequired[Sequence[PropertyPredicateTypeDef]]
    SearchText: NotRequired[str]
    SortCriteria: NotRequired[Sequence[SortCriterionTypeDef]]
    MaxResults: NotRequired[int]
    ResourceShareType: NotRequired[ResourceShareTypeType]
    IncludeStatusDetails: NotRequired[bool]


SelectFieldsUnionTypeDef = Union[SelectFieldsTypeDef, SelectFieldsOutputTypeDef]
SelectFromCollectionUnionTypeDef = Union[
    SelectFromCollectionTypeDef, SelectFromCollectionOutputTypeDef
]
SerDeInfoUnionTypeDef = Union[SerDeInfoTypeDef, SerDeInfoOutputTypeDef]
SkewedInfoUnionTypeDef = Union[SkewedInfoTypeDef, SkewedInfoOutputTypeDef]
SourceTableConfigUnionTypeDef = Union[SourceTableConfigTypeDef, SourceTableConfigOutputTypeDef]
SpigotUnionTypeDef = Union[SpigotTypeDef, SpigotOutputTypeDef]
SplitFieldsUnionTypeDef = Union[SplitFieldsTypeDef, SplitFieldsOutputTypeDef]


class StatementOutputTypeDef(TypedDict):
    Data: NotRequired[StatementOutputDataTypeDef]
    ExecutionCount: NotRequired[int]
    Status: NotRequired[StatementStateType]
    ErrorName: NotRequired[str]
    ErrorValue: NotRequired[str]
    Traceback: NotRequired[list[str]]


class StatisticAnnotationTypeDef(TypedDict):
    ProfileId: NotRequired[str]
    StatisticId: NotRequired[str]
    StatisticRecordedOn: NotRequired[datetime]
    InclusionAnnotation: NotRequired[TimestampedInclusionAnnotationOutputTypeDef]


class StatisticSummaryOutputTypeDef(TypedDict):
    StatisticId: NotRequired[str]
    ProfileId: NotRequired[str]
    RunIdentifier: NotRequired[RunIdentifierTypeDef]
    StatisticName: NotRequired[str]
    DoubleValue: NotRequired[float]
    DistributionValue: NotRequired[DistributionDataOutputTypeDef]
    EvaluationLevel: NotRequired[StatisticEvaluationLevelType]
    ColumnsReferenced: NotRequired[list[str]]
    ReferencedDatasets: NotRequired[list[str]]
    StatisticProperties: NotRequired[dict[str, str]]
    RecordedOn: NotRequired[datetime]
    InclusionAnnotation: NotRequired[TimestampedInclusionAnnotationOutputTypeDef]


TransformConfigParameterUnionTypeDef = Union[
    TransformConfigParameterTypeDef, TransformConfigParameterOutputTypeDef
]
UnionUnionTypeDef = Union[UnionTypeDef, UnionOutputTypeDef]


class UpdateClassifierRequestTypeDef(TypedDict):
    GrokClassifier: NotRequired[UpdateGrokClassifierRequestTypeDef]
    XMLClassifier: NotRequired[UpdateXMLClassifierRequestTypeDef]
    JsonClassifier: NotRequired[UpdateJsonClassifierRequestTypeDef]
    CsvClassifier: NotRequired[UpdateCsvClassifierRequestTypeDef]


UpsertRedshiftTargetOptionsUnionTypeDef = Union[
    UpsertRedshiftTargetOptionsTypeDef, UpsertRedshiftTargetOptionsOutputTypeDef
]


class ViewDefinitionInputTypeDef(TypedDict):
    IsProtected: NotRequired[bool]
    IsManaged: NotRequired[bool]
    Definer: NotRequired[str]
    Representations: NotRequired[Sequence[ViewRepresentationInputTypeDef]]
    ViewVersionId: NotRequired[int]
    ViewVersionToken: NotRequired[str]
    RefreshSeconds: NotRequired[int]
    LastRefreshType: NotRequired[LastRefreshTypeType]
    SubObjects: NotRequired[Sequence[str]]
    SubObjectVersionIds: NotRequired[Sequence[int]]
    SubObjectsStatistics: NotRequired[Sequence[SubObjectStatisticsTypeDef]]
    SparkPipelineInfo: NotRequired[Mapping[str, str]]


class ViewDefinitionTypeDef(TypedDict):
    IsProtected: NotRequired[bool]
    IsManaged: NotRequired[bool]
    Definer: NotRequired[str]
    ViewVersionId: NotRequired[int]
    ViewVersionToken: NotRequired[str]
    RefreshSeconds: NotRequired[int]
    LastRefreshType: NotRequired[LastRefreshTypeType]
    SubObjects: NotRequired[list[str]]
    SubObjectVersionIds: NotRequired[list[int]]
    SubObjectsStatistics: NotRequired[list[SubObjectStatisticsTypeDef]]
    Representations: NotRequired[list[ViewRepresentationTypeDef]]
    SparkPipelineInfo: NotRequired[dict[str, str]]


ActionUnionTypeDef = Union[ActionTypeDef, ActionOutputTypeDef]


class AggregateTypeDef(TypedDict):
    Name: str
    Inputs: Sequence[str]
    Groups: Sequence[Sequence[str]]
    Aggs: Sequence[AggregateOperationUnionTypeDef]


class AuthConfigurationTypeDef(TypedDict):
    AuthenticationType: PropertyTypeDef
    SecretArn: NotRequired[PropertyTypeDef]
    OAuth2Properties: NotRequired[dict[str, PropertyTypeDef]]
    BasicAuthenticationProperties: NotRequired[dict[str, PropertyTypeDef]]
    CustomAuthenticationProperties: NotRequired[dict[str, PropertyTypeDef]]


class ComputeEnvironmentConfigurationTypeDef(TypedDict):
    Name: str
    Description: str
    ComputeEnvironment: ComputeEnvironmentType
    SupportedAuthenticationTypes: list[AuthenticationTypeType]
    ConnectionOptions: dict[str, PropertyTypeDef]
    ConnectionPropertyNameOverrides: dict[str, str]
    ConnectionOptionNameOverrides: dict[str, str]
    ConnectionPropertiesRequiredOverrides: list[str]
    PhysicalConnectionPropertiesRequired: NotRequired[bool]


class AmazonRedshiftSourceOutputTypeDef(TypedDict):
    Name: NotRequired[str]
    Data: NotRequired[AmazonRedshiftNodeDataOutputTypeDef]


class AmazonRedshiftTargetOutputTypeDef(TypedDict):
    Name: NotRequired[str]
    Data: NotRequired[AmazonRedshiftNodeDataOutputTypeDef]
    Inputs: NotRequired[list[str]]


AmazonRedshiftNodeDataUnionTypeDef = Union[
    AmazonRedshiftNodeDataTypeDef, AmazonRedshiftNodeDataOutputTypeDef
]


class SnowflakeTargetOutputTypeDef(TypedDict):
    Name: str
    Data: SnowflakeNodeDataOutputTypeDef
    Inputs: NotRequired[list[str]]


SnowflakeNodeDataUnionTypeDef = Union[SnowflakeNodeDataTypeDef, SnowflakeNodeDataOutputTypeDef]


class BatchGetIterableFormsResponseTypeDef(TypedDict):
    Items: list[IterableFormItemTypeDef]
    Errors: list[ItemErrorTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef


class PartitionIndexDescriptorTypeDef(TypedDict):
    IndexName: str
    Keys: list[KeySchemaElementTypeDef]
    IndexStatus: PartitionIndexStatusType
    BackfillErrors: NotRequired[list[BackfillErrorTypeDef]]


class BatchStopJobRunResponseTypeDef(TypedDict):
    SuccessfulSubmissions: list[BatchStopJobRunSuccessfulSubmissionTypeDef]
    Errors: list[BatchStopJobRunErrorTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef


class BatchUpdatePartitionResponseTypeDef(TypedDict):
    Errors: list[BatchUpdatePartitionFailureEntryTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef


class AssetsSyncConfigurationTypeDef(TypedDict):
    Status: SyncStatusType
    RefreshIntervalMinutes: NotRequired[int]
    ManagedCrawlerDetails: NotRequired[ManagedCrawlerDetailsTypeDef]


class LineageSyncConfigurationTypeDef(TypedDict):
    Status: SyncStatusType
    RefreshIntervalMinutes: NotRequired[int]
    ManagedCrawlerDetails: NotRequired[ManagedCrawlerDetailsTypeDef]


class BatchCreatePartitionResponseTypeDef(TypedDict):
    Errors: list[PartitionErrorTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef


class BatchDeletePartitionResponseTypeDef(TypedDict):
    Errors: list[PartitionErrorTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef


class BatchDeleteTableResponseTypeDef(TypedDict):
    Errors: list[TableErrorTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef


class BatchDeleteTableVersionResponseTypeDef(TypedDict):
    Errors: list[TableVersionErrorTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef


class StatusDetailsPaginatorTypeDef(TypedDict):
    RequestedChange: NotRequired[dict[str, Any]]
    ViewValidations: NotRequired[list[ViewValidationTypeDef]]


class StatusDetailsTypeDef(TypedDict):
    RequestedChange: NotRequired[dict[str, Any]]
    ViewValidations: NotRequired[list[ViewValidationTypeDef]]


class FieldDefinitionOutputTypeDef(TypedDict):
    Name: str
    FieldDataType: FieldDataTypeType
    ResponseDateFormat: NotRequired[str]
    IsPartitionable: NotRequired[bool]
    IsNullable: NotRequired[bool]
    IsQueryable: NotRequired[bool]
    IsOrderable: NotRequired[bool]
    FilterOverrides: NotRequired[FilterOverridesOutputTypeDef]


class FieldDefinitionTypeDef(TypedDict):
    Name: str
    FieldDataType: FieldDataTypeType
    ResponseDateFormat: NotRequired[str]
    IsPartitionable: NotRequired[bool]
    IsNullable: NotRequired[bool]
    IsQueryable: NotRequired[bool]
    IsOrderable: NotRequired[bool]
    FilterOverrides: NotRequired[FilterOverridesTypeDef]


DecimalNumberUnionTypeDef = Union[DecimalNumberTypeDef, DecimalNumberOutputTypeDef]


class BatchGetBlueprintsResponseTypeDef(TypedDict):
    Blueprints: list[BlueprintTypeDef]
    MissingBlueprints: list[str]
    ResponseMetadata: ResponseMetadataTypeDef


class GetBlueprintResponseTypeDef(TypedDict):
    Blueprint: BlueprintTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


GovernedCatalogTargetUnionTypeDef = Union[
    GovernedCatalogTargetTypeDef, GovernedCatalogTargetOutputTypeDef
]
S3CatalogTargetUnionTypeDef = Union[S3CatalogTargetTypeDef, S3CatalogTargetOutputTypeDef]
S3IcebergCatalogTargetUnionTypeDef = Union[
    S3IcebergCatalogTargetTypeDef, S3IcebergCatalogTargetOutputTypeDef
]


class ProfilingResultsOptionsTypeDef(TypedDict):
    WriteProfilingResultsEnabled: NotRequired[bool]
    CatalogTableConfig: NotRequired[CatalogTableConfigOptionsTypeDef]
    DistributionResults: NotRequired[DistributionResultsOptionsTypeDef]


class GetClassifierResponseTypeDef(TypedDict):
    Classifier: ClassifierTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


class GetClassifiersResponseTypeDef(TypedDict):
    Classifiers: list[ClassifierTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class GetDataflowGraphResponseTypeDef(TypedDict):
    DagNodes: list[CodeGenNodeOutputTypeDef]
    DagEdges: list[CodeGenEdgeTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef


CodeGenNodeUnionTypeDef = Union[CodeGenNodeTypeDef, CodeGenNodeOutputTypeDef]


class GetMappingRequestTypeDef(TypedDict):
    Source: CatalogEntryTypeDef
    Sinks: NotRequired[Sequence[CatalogEntryTypeDef]]
    Location: NotRequired[LocationTypeDef]


GetPlanRequestTypeDef = TypedDict(
    "GetPlanRequestTypeDef",
    {
        "Mapping": Sequence[MappingEntryTypeDef],
        "Source": CatalogEntryTypeDef,
        "Sinks": NotRequired[Sequence[CatalogEntryTypeDef]],
        "Location": NotRequired[LocationTypeDef],
        "Language": NotRequired[LanguageType],
        "AdditionalPlanOptionsMap": NotRequired[Mapping[str, str]],
    },
)


class GetColumnStatisticsTaskSettingsResponseTypeDef(TypedDict):
    ColumnStatisticsTaskSettings: ColumnStatisticsTaskSettingsTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


DateColumnStatisticsDataUnionTypeDef = Union[
    DateColumnStatisticsDataTypeDef, DateColumnStatisticsDataOutputTypeDef
]
KafkaStreamingSourceOptionsUnionTypeDef = Union[
    KafkaStreamingSourceOptionsTypeDef, KafkaStreamingSourceOptionsOutputTypeDef
]
KinesisStreamingSourceOptionsUnionTypeDef = Union[
    KinesisStreamingSourceOptionsTypeDef, KinesisStreamingSourceOptionsOutputTypeDef
]


class GetUnfilteredPartitionMetadataRequestTypeDef(TypedDict):
    CatalogId: str
    DatabaseName: str
    TableName: str
    PartitionValues: Sequence[str]
    SupportedPermissionTypes: Sequence[PermissionTypeType]
    Region: NotRequired[str]
    AuditContext: NotRequired[AuditContextTypeDef]
    QuerySessionContext: NotRequired[QuerySessionContextTypeDef]


class GetUnfilteredPartitionsMetadataRequestTypeDef(TypedDict):
    CatalogId: str
    DatabaseName: str
    TableName: str
    SupportedPermissionTypes: Sequence[PermissionTypeType]
    Region: NotRequired[str]
    Expression: NotRequired[str]
    AuditContext: NotRequired[AuditContextTypeDef]
    NextToken: NotRequired[str]
    Segment: NotRequired[SegmentTypeDef]
    MaxResults: NotRequired[int]
    QuerySessionContext: NotRequired[QuerySessionContextTypeDef]


class GetUnfilteredTableMetadataRequestTypeDef(TypedDict):
    CatalogId: str
    DatabaseName: str
    Name: str
    SupportedPermissionTypes: Sequence[PermissionTypeType]
    Region: NotRequired[str]
    AuditContext: NotRequired[AuditContextTypeDef]
    ParentResourceArn: NotRequired[str]
    RootResourceArn: NotRequired[str]
    SupportedDialect: NotRequired[SupportedDialectTypeDef]
    Permissions: NotRequired[Sequence[PermissionType]]
    QuerySessionContext: NotRequired[QuerySessionContextTypeDef]


ResourceUriUnionTypeDef = Union[ResourceUriTypeDef, ResourceUriOutputTypeDef]


class GetMLTaskRunsRequestTypeDef(TypedDict):
    TransformId: str
    NextToken: NotRequired[str]
    MaxResults: NotRequired[int]
    Filter: NotRequired[TaskRunFilterCriteriaTypeDef]
    Sort: NotRequired[TaskRunSortCriteriaTypeDef]


class ListDataQualityStatisticAnnotationsRequestTypeDef(TypedDict):
    StatisticId: NotRequired[str]
    ProfileId: NotRequired[str]
    TimestampFilter: NotRequired[TimestampFilterTypeDef]
    MaxResults: NotRequired[int]
    NextToken: NotRequired[str]


class ListDataQualityStatisticsRequestTypeDef(TypedDict):
    StatisticId: NotRequired[str]
    ProfileId: NotRequired[str]
    TimestampFilter: NotRequired[TimestampFilterTypeDef]
    MaxResults: NotRequired[int]
    NextToken: NotRequired[str]


TimestampedInclusionAnnotationUnionTypeDef = Union[
    TimestampedInclusionAnnotationTypeDef, TimestampedInclusionAnnotationOutputTypeDef
]
TriggerTypeDef = TypedDict(
    "TriggerTypeDef",
    {
        "Name": NotRequired[str],
        "WorkflowName": NotRequired[str],
        "Id": NotRequired[str],
        "Type": NotRequired[TriggerTypeType],
        "State": NotRequired[TriggerStateType],
        "Description": NotRequired[str],
        "Schedule": NotRequired[str],
        "Actions": NotRequired[list[ActionOutputTypeDef]],
        "Predicate": NotRequired[PredicateOutputTypeDef],
        "EventBatchingCondition": NotRequired[EventBatchingConditionTypeDef],
    },
)
PredicateUnionTypeDef = Union[PredicateTypeDef, PredicateOutputTypeDef]


class GetUsageProfileResponseTypeDef(TypedDict):
    Name: str
    Description: str
    Configuration: ProfileConfigurationOutputTypeDef
    CreatedOn: datetime
    LastModifiedOn: datetime
    ResponseMetadata: ResponseMetadataTypeDef


ProfileConfigurationUnionTypeDef = Union[
    ProfileConfigurationTypeDef, ProfileConfigurationOutputTypeDef
]


class EvaluationMetricsTypeDef(TypedDict):
    TransformType: Literal["FIND_MATCHES"]
    FindMatchesMetrics: NotRequired[FindMatchesMetricsTypeDef]


class ListConnectionTypesResponseTypeDef(TypedDict):
    ConnectionTypes: list[ConnectionTypeBriefTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class CreateSessionRequestTypeDef(TypedDict):
    Id: str
    Role: str
    Command: SessionCommandTypeDef
    Description: NotRequired[str]
    Timeout: NotRequired[int]
    IdleTimeout: NotRequired[int]
    DefaultArguments: NotRequired[Mapping[str, str]]
    Connections: NotRequired[ConnectionsListUnionTypeDef]
    MaxCapacity: NotRequired[float]
    NumberOfWorkers: NotRequired[int]
    WorkerType: NotRequired[WorkerTypeType]
    SecurityConfiguration: NotRequired[str]
    GlueVersion: NotRequired[str]
    Tags: NotRequired[Mapping[str, str]]
    RequestOrigin: NotRequired[str]
    SessionType: NotRequired[SessionTypeType]


class BasicAuthenticationPropertiesTypeDef(TypedDict):
    Username: NotRequired[ConnectorPropertyUnionTypeDef]
    Password: NotRequired[ConnectorPropertyUnionTypeDef]


class ClientCredentialsPropertiesTypeDef(TypedDict):
    TokenUrl: NotRequired[ConnectorPropertyUnionTypeDef]
    RequestMethod: NotRequired[HTTPMethodType]
    ContentType: NotRequired[ContentTypeType]
    ClientId: NotRequired[ConnectorPropertyUnionTypeDef]
    ClientSecret: NotRequired[ConnectorPropertyUnionTypeDef]
    Scope: NotRequired[ConnectorPropertyUnionTypeDef]
    TokenUrlParameters: NotRequired[Sequence[ConnectorPropertyTypeDef]]


class ConnectionPropertiesConfigurationTypeDef(TypedDict):
    Url: NotRequired[ConnectorPropertyUnionTypeDef]
    AdditionalRequestParameters: NotRequired[Sequence[ConnectorPropertyUnionTypeDef]]


class ConnectorAuthorizationCodePropertiesTypeDef(TypedDict):
    AuthorizationCodeUrl: NotRequired[ConnectorPropertyUnionTypeDef]
    AuthorizationCode: NotRequired[ConnectorPropertyUnionTypeDef]
    RedirectUri: NotRequired[ConnectorPropertyUnionTypeDef]
    TokenUrl: NotRequired[ConnectorPropertyUnionTypeDef]
    RequestMethod: NotRequired[HTTPMethodType]
    ContentType: NotRequired[ContentTypeType]
    ClientId: NotRequired[ConnectorPropertyUnionTypeDef]
    ClientSecret: NotRequired[ConnectorPropertyUnionTypeDef]
    Scope: NotRequired[ConnectorPropertyUnionTypeDef]
    Prompt: NotRequired[ConnectorPropertyUnionTypeDef]
    TokenUrlParameters: NotRequired[Sequence[ConnectorPropertyTypeDef]]


class CustomAuthenticationPropertiesTypeDef(TypedDict):
    AuthenticationParameters: Sequence[ConnectorPropertyUnionTypeDef]


class JWTBearerPropertiesTypeDef(TypedDict):
    TokenUrl: NotRequired[ConnectorPropertyUnionTypeDef]
    RequestMethod: NotRequired[HTTPMethodType]
    ContentType: NotRequired[ContentTypeType]
    JwtToken: NotRequired[ConnectorPropertyUnionTypeDef]
    TokenUrlParameters: NotRequired[Sequence[ConnectorPropertyTypeDef]]


class CrawlerTypeDef(TypedDict):
    Name: NotRequired[str]
    Role: NotRequired[str]
    Targets: NotRequired[CrawlerTargetsOutputTypeDef]
    DatabaseName: NotRequired[str]
    Description: NotRequired[str]
    Classifiers: NotRequired[list[str]]
    RecrawlPolicy: NotRequired[RecrawlPolicyTypeDef]
    SchemaChangePolicy: NotRequired[SchemaChangePolicyTypeDef]
    LineageConfiguration: NotRequired[LineageConfigurationTypeDef]
    State: NotRequired[CrawlerStateType]
    TablePrefix: NotRequired[str]
    Schedule: NotRequired[ScheduleTypeDef]
    CrawlElapsedTime: NotRequired[int]
    CreationTime: NotRequired[datetime]
    LastUpdated: NotRequired[datetime]
    LastCrawl: NotRequired[LastCrawlInfoTypeDef]
    Version: NotRequired[int]
    Configuration: NotRequired[str]
    CrawlerSecurityConfiguration: NotRequired[str]
    LakeFormationConfiguration: NotRequired[LakeFormationConfigurationTypeDef]
    CatalogId: NotRequired[str]


CrawlerTargetsUnionTypeDef = Union[CrawlerTargetsTypeDef, CrawlerTargetsOutputTypeDef]


class ListDataQualityRulesetsRequestTypeDef(TypedDict):
    NextToken: NotRequired[str]
    MaxResults: NotRequired[int]
    Filter: NotRequired[DataQualityRulesetFilterCriteriaTypeDef]
    Tags: NotRequired[Mapping[str, str]]


class ListDataQualityRulesetsResponseTypeDef(TypedDict):
    Rulesets: list[DataQualityRulesetListDetailsTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class ListIntegrationResourcePropertiesResponseTypeDef(TypedDict):
    IntegrationResourcePropertyList: list[IntegrationResourcePropertyTypeDef]
    Marker: str
    ResponseMetadata: ResponseMetadataTypeDef


class DescribeInboundIntegrationsResponseTypeDef(TypedDict):
    InboundIntegrations: list[InboundIntegrationTypeDef]
    Marker: str
    ResponseMetadata: ResponseMetadataTypeDef


class DescribeIntegrationsResponseTypeDef(TypedDict):
    Integrations: list[IntegrationTypeDef]
    Marker: str
    ResponseMetadata: ResponseMetadataTypeDef


class CreateSessionResponseTypeDef(TypedDict):
    Session: SessionTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


class GetSessionResponseTypeDef(TypedDict):
    Session: SessionTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


class ListSessionsResponseTypeDef(TypedDict):
    Ids: list[str]
    Sessions: list[SessionTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


EvaluateDataQualityMultiFrameUnionTypeDef = Union[
    EvaluateDataQualityMultiFrameTypeDef, EvaluateDataQualityMultiFrameOutputTypeDef
]
EvaluateDataQualityUnionTypeDef = Union[
    EvaluateDataQualityTypeDef, EvaluateDataQualityOutputTypeDef
]


class GetDataCatalogEncryptionSettingsResponseTypeDef(TypedDict):
    DataCatalogEncryptionSettings: DataCatalogEncryptionSettingsTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


class PutDataCatalogEncryptionSettingsRequestTypeDef(TypedDict):
    DataCatalogEncryptionSettings: DataCatalogEncryptionSettingsTypeDef
    CatalogId: NotRequired[str]


class DatabaseTypeDef(TypedDict):
    Name: str
    Description: NotRequired[str]
    LocationUri: NotRequired[str]
    Parameters: NotRequired[dict[str, str]]
    CreateTime: NotRequired[datetime]
    CreateTableDefaultPermissions: NotRequired[list[PrincipalPermissionsOutputTypeDef]]
    TargetDatabase: NotRequired[DatabaseIdentifierTypeDef]
    CatalogId: NotRequired[str]
    FederatedDatabase: NotRequired[FederatedDatabaseTypeDef]


PrincipalPermissionsUnionTypeDef = Union[
    PrincipalPermissionsTypeDef, PrincipalPermissionsOutputTypeDef
]
DataQualityEvaluationConfigDataSourceUnionTypeDef = Union[
    DataQualityEvaluationConfigDataSourceTypeDef, DataQualityEvaluationConfigDataSourceOutputTypeDef
]


class DataQualityEvaluationConfigListDetailsTypeDef(TypedDict):
    Name: NotRequired[str]
    EvaluationRunMode: NotRequired[DataQualityEvaluationRunModeType]
    CreatedOn: NotRequired[datetime]
    LastModifiedOn: NotRequired[datetime]
    Level: NotRequired[DataQualityEvaluationConfigLevelType]
    DataSource: NotRequired[DataQualityEvaluationConfigListDataSourceTypeDef]
    RulesetName: NotRequired[str]
    ManagedRulesetName: NotRequired[DataQualityEvaluationConfigManagedRulesetType]
    PauseRuns: NotRequired[bool]


class DataQualityObservationOutputTypeDef(TypedDict):
    Description: NotRequired[str]
    MetricBasedObservation: NotRequired[MetricBasedObservationOutputTypeDef]


MetricBasedObservationUnionTypeDef = Union[
    MetricBasedObservationTypeDef, MetricBasedObservationOutputTypeDef
]


class DataQualityResultDescriptionTypeDef(TypedDict):
    ResultId: NotRequired[str]
    EvaluationRunMode: NotRequired[DataQualityEvaluationRunModeType]
    DataQualityEvaluationConfig: NotRequired[str]
    DataSource: NotRequired[DataSourceOutputTypeDef]
    JobName: NotRequired[str]
    JobRunId: NotRequired[str]
    StartedOn: NotRequired[datetime]


class DataQualityResultsV2DescriptionTypeDef(TypedDict):
    ResultId: NotRequired[str]
    EvaluationRunMode: NotRequired[DataQualityEvaluationRunModeType]
    DataQualityEvaluationConfig: NotRequired[str]
    DataSource: NotRequired[DataSourceOutputTypeDef]
    ResultPublishedOn: NotRequired[datetime]
    Dimensions: NotRequired[dict[str, str]]
    EvaluationContext: NotRequired[str]
    Descriptors: NotRequired[dict[str, str]]


class DataQualityRuleRecommendationRunDescriptionTypeDef(TypedDict):
    RunId: NotRequired[str]
    Status: NotRequired[TaskStatusTypeType]
    StartedOn: NotRequired[datetime]
    DataSource: NotRequired[DataSourceOutputTypeDef]
    CreatedRulesetName: NotRequired[str]
    RecommendationMode: NotRequired[RecommendationModeType]


class DataQualityRulesetEvaluationRunDescriptionTypeDef(TypedDict):
    RunId: NotRequired[str]
    Status: NotRequired[TaskStatusTypeType]
    StartedOn: NotRequired[datetime]
    DataSource: NotRequired[DataSourceOutputTypeDef]


class GetDataQualityRuleRecommendationRunResponseTypeDef(TypedDict):
    RunId: str
    DataSource: DataSourceOutputTypeDef
    Role: str
    NumberOfWorkers: int
    Timeout: int
    Status: TaskStatusTypeType
    ErrorString: str
    StartedOn: datetime
    LastModifiedOn: datetime
    CompletedOn: datetime
    ExecutionTime: int
    RecommendedRuleset: str
    CreatedRulesetName: str
    DataQualitySecurityConfiguration: str
    AdditionalRunOptions: DataQualityRuleRecommendationRunAdditionalRunOptionsTypeDef
    RecommendationMode: RecommendationModeType
    ResponseMetadata: ResponseMetadataTypeDef


class DropNullFieldsOutputTypeDef(TypedDict):
    Name: str
    Inputs: list[str]
    NullCheckBoxList: NotRequired[NullCheckBoxListTypeDef]
    NullTextList: NotRequired[list[NullValueFieldTypeDef]]


class DropNullFieldsTypeDef(TypedDict):
    Name: str
    Inputs: Sequence[str]
    NullCheckBoxList: NotRequired[NullCheckBoxListTypeDef]
    NullTextList: NotRequired[Sequence[NullValueFieldTypeDef]]


ColumnStatisticsDataOutputTypeDef = TypedDict(
    "ColumnStatisticsDataOutputTypeDef",
    {
        "Type": ColumnStatisticsTypeType,
        "BooleanColumnStatisticsData": NotRequired[BooleanColumnStatisticsDataTypeDef],
        "DateColumnStatisticsData": NotRequired[DateColumnStatisticsDataOutputTypeDef],
        "DecimalColumnStatisticsData": NotRequired[DecimalColumnStatisticsDataOutputTypeDef],
        "DoubleColumnStatisticsData": NotRequired[DoubleColumnStatisticsDataTypeDef],
        "LongColumnStatisticsData": NotRequired[LongColumnStatisticsDataTypeDef],
        "StringColumnStatisticsData": NotRequired[StringColumnStatisticsDataTypeDef],
        "BinaryColumnStatisticsData": NotRequired[BinaryColumnStatisticsDataTypeDef],
    },
)


class StorageDescriptorOutputTypeDef(TypedDict):
    Columns: NotRequired[list[ColumnOutputTypeDef]]
    Location: NotRequired[str]
    AdditionalLocations: NotRequired[list[str]]
    InputFormat: NotRequired[str]
    OutputFormat: NotRequired[str]
    Compressed: NotRequired[bool]
    NumberOfBuckets: NotRequired[int]
    SerdeInfo: NotRequired[SerDeInfoOutputTypeDef]
    BucketColumns: NotRequired[list[str]]
    SortColumns: NotRequired[list[OrderTypeDef]]
    Parameters: NotRequired[dict[str, str]]
    SkewedInfo: NotRequired[SkewedInfoOutputTypeDef]
    StoredAsSubDirectories: NotRequired[bool]
    SchemaReference: NotRequired[SchemaReferenceTypeDef]


S3DeltaDirectTargetUnionTypeDef = Union[
    S3DeltaDirectTargetTypeDef, S3DeltaDirectTargetOutputTypeDef
]
S3GlueParquetTargetUnionTypeDef = Union[
    S3GlueParquetTargetTypeDef, S3GlueParquetTargetOutputTypeDef
]
S3HudiDirectTargetUnionTypeDef = Union[S3HudiDirectTargetTypeDef, S3HudiDirectTargetOutputTypeDef]


class DataQualityAnalyzerResultTypeDef(TypedDict):
    Name: NotRequired[str]
    Description: NotRequired[str]
    EvaluationMessage: NotRequired[str]
    EvaluatedMetrics: NotRequired[Mapping[str, float]]
    EvaluatedDistributions: NotRequired[Mapping[str, DistributionDataUnionTypeDef]]


class SecurityConfigurationTypeDef(TypedDict):
    Name: NotRequired[str]
    CreatedTimeStamp: NotRequired[datetime]
    EncryptionConfiguration: NotRequired[EncryptionConfigurationOutputTypeDef]


EncryptionConfigurationUnionTypeDef = Union[
    EncryptionConfigurationTypeDef, EncryptionConfigurationOutputTypeDef
]


class DeleteSchemaVersionsResponseTypeDef(TypedDict):
    SchemaVersionErrors: list[SchemaVersionErrorItemTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef


class GetDataCatalogExportConfigurationOutputTypeDef(TypedDict):
    CreatedAt: datetime
    UpdatedAt: datetime
    S3TablesConfiguration: S3TablesConfigurationResultTypeDef
    Assets: AssetsExportResultTypeDef
    Lineage: LineageExportResultTypeDef
    DataQuality: DataQualityExportResultTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


class PutDataCatalogExportConfigurationInputTypeDef(TypedDict):
    ClientToken: NotRequired[str]
    S3TablesConfiguration: NotRequired[S3TablesConfigurationTypeDef]
    Assets: NotRequired[AssetsExportTypeDef]
    Lineage: NotRequired[LineageExportTypeDef]
    DataQuality: NotRequired[DataQualityExportTypeDef]


class PutDataCatalogExportConfigurationOutputTypeDef(TypedDict):
    S3TablesConfiguration: S3TablesConfigurationTypeDef
    Assets: AssetsExportTypeDef
    Lineage: LineageExportTypeDef
    DataQuality: DataQualityExportTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


class CursorConfigurationTypeDef(TypedDict):
    NextPage: ExtractedParameterTypeDef
    LimitParameter: NotRequired[ExtractedParameterTypeDef]


class OffsetConfigurationTypeDef(TypedDict):
    OffsetParameter: ExtractedParameterTypeDef
    LimitParameter: ExtractedParameterTypeDef


class FilterOutputTypeDef(TypedDict):
    Name: str
    Inputs: list[str]
    LogicalOperator: FilterLogicalOperatorType
    Filters: list[FilterExpressionOutputTypeDef]


class GroupFiltersOutputTypeDef(TypedDict):
    GroupName: str
    Filters: list[FilterExpressionOutputTypeDef]
    LogicalOperator: FilterLogicalOperatorType


class FilterExpressionTypeDef(TypedDict):
    Operation: FilterOperationType
    Values: Sequence[FilterValueUnionTypeDef]
    Negated: NotRequired[bool]


class UpdateMLTransformRequestTypeDef(TypedDict):
    TransformId: str
    Name: NotRequired[str]
    Description: NotRequired[str]
    Parameters: NotRequired[TransformParametersTypeDef]
    Role: NotRequired[str]
    GlueVersion: NotRequired[str]
    MaxCapacity: NotRequired[float]
    WorkerType: NotRequired[WorkerTypeType]
    NumberOfWorkers: NotRequired[int]
    Timeout: NotRequired[int]
    MaxRetries: NotRequired[int]


class GetMLTransformsRequestTypeDef(TypedDict):
    NextToken: NotRequired[str]
    MaxResults: NotRequired[int]
    Filter: NotRequired[TransformFilterCriteriaTypeDef]
    Sort: NotRequired[TransformSortCriteriaTypeDef]


class ListMLTransformsRequestTypeDef(TypedDict):
    NextToken: NotRequired[str]
    MaxResults: NotRequired[int]
    Filter: NotRequired[TransformFilterCriteriaTypeDef]
    Sort: NotRequired[TransformSortCriteriaTypeDef]
    Tags: NotRequired[Mapping[str, str]]


class AthenaConnectorSourceOutputTypeDef(TypedDict):
    Name: str
    ConnectionName: str
    ConnectorName: str
    ConnectionType: str
    SchemaName: str
    ConnectionTable: NotRequired[str]
    OutputSchemas: NotRequired[list[GlueSchemaOutputTypeDef]]


class CatalogDeltaSourceOutputTypeDef(TypedDict):
    Name: str
    Database: str
    Table: str
    AdditionalDeltaOptions: NotRequired[dict[str, str]]
    OutputSchemas: NotRequired[list[GlueSchemaOutputTypeDef]]


class CatalogHudiSourceOutputTypeDef(TypedDict):
    Name: str
    Database: str
    Table: str
    AdditionalHudiOptions: NotRequired[dict[str, str]]
    OutputSchemas: NotRequired[list[GlueSchemaOutputTypeDef]]


class CatalogIcebergSourceOutputTypeDef(TypedDict):
    Name: str
    Database: str
    Table: str
    AdditionalIcebergOptions: NotRequired[dict[str, str]]
    OutputSchemas: NotRequired[list[GlueSchemaOutputTypeDef]]


class CatalogSourceOutputTypeDef(TypedDict):
    Name: str
    Database: str
    Table: str
    PartitionPredicate: NotRequired[str]
    OutputSchemas: NotRequired[list[GlueSchemaOutputTypeDef]]


class ConnectorDataSourceOutputTypeDef(TypedDict):
    Name: str
    ConnectionType: str
    Data: dict[str, str]
    OutputSchemas: NotRequired[list[GlueSchemaOutputTypeDef]]


class CustomCodeOutputTypeDef(TypedDict):
    Name: str
    Inputs: list[str]
    Code: str
    ClassName: str
    OutputSchemas: NotRequired[list[GlueSchemaOutputTypeDef]]


class DirectJDBCSourceOutputTypeDef(TypedDict):
    Name: str
    Database: str
    Table: str
    ConnectionName: str
    ConnectionType: JDBCConnectionTypeType
    RedshiftTmpDir: NotRequired[str]
    OutputSchemas: NotRequired[list[GlueSchemaOutputTypeDef]]


class DynamicTransformOutputTypeDef(TypedDict):
    Name: str
    TransformName: str
    Inputs: list[str]
    FunctionName: str
    Path: str
    Parameters: NotRequired[list[TransformConfigParameterOutputTypeDef]]
    Version: NotRequired[str]
    OutputSchemas: NotRequired[list[GlueSchemaOutputTypeDef]]


class DynamoDBELTConnectorSourceOutputTypeDef(TypedDict):
    Name: str
    ConnectionOptions: NotRequired[DDBELTConnectionOptionsTypeDef]
    OutputSchemas: NotRequired[list[GlueSchemaOutputTypeDef]]


class JDBCConnectorSourceOutputTypeDef(TypedDict):
    Name: str
    ConnectionName: str
    ConnectorName: str
    ConnectionType: str
    AdditionalOptions: NotRequired[JDBCConnectorOptionsOutputTypeDef]
    ConnectionTable: NotRequired[str]
    Query: NotRequired[str]
    OutputSchemas: NotRequired[list[GlueSchemaOutputTypeDef]]


class JDBCConnectorTargetOutputTypeDef(TypedDict):
    Name: str
    Inputs: list[str]
    ConnectionName: str
    ConnectionTable: str
    ConnectorName: str
    ConnectionType: str
    AdditionalOptions: NotRequired[dict[str, str]]
    OutputSchemas: NotRequired[list[GlueSchemaOutputTypeDef]]


class S3CatalogDeltaSourceOutputTypeDef(TypedDict):
    Name: str
    Database: str
    Table: str
    AdditionalDeltaOptions: NotRequired[dict[str, str]]
    OutputSchemas: NotRequired[list[GlueSchemaOutputTypeDef]]


class S3CatalogHudiSourceOutputTypeDef(TypedDict):
    Name: str
    Database: str
    Table: str
    AdditionalHudiOptions: NotRequired[dict[str, str]]
    OutputSchemas: NotRequired[list[GlueSchemaOutputTypeDef]]


class S3CatalogIcebergSourceOutputTypeDef(TypedDict):
    Name: str
    Database: str
    Table: str
    AdditionalIcebergOptions: NotRequired[dict[str, str]]
    OutputSchemas: NotRequired[list[GlueSchemaOutputTypeDef]]


class S3CsvSourceOutputTypeDef(TypedDict):
    Name: str
    Paths: list[str]
    Separator: SeparatorType
    QuoteChar: QuoteCharType
    CompressionType: NotRequired[CompressionTypeType]
    Exclusions: NotRequired[list[str]]
    GroupSize: NotRequired[str]
    GroupFiles: NotRequired[str]
    Recurse: NotRequired[bool]
    MaxBand: NotRequired[int]
    MaxFilesInBand: NotRequired[int]
    AdditionalOptions: NotRequired[S3DirectSourceAdditionalOptionsTypeDef]
    Escaper: NotRequired[str]
    Multiline: NotRequired[bool]
    WithHeader: NotRequired[bool]
    WriteHeader: NotRequired[bool]
    SkipFirst: NotRequired[bool]
    OptimizePerformance: NotRequired[bool]
    OutputSchemas: NotRequired[list[GlueSchemaOutputTypeDef]]


class S3DeltaCatalogTargetOutputTypeDef(TypedDict):
    Name: str
    Inputs: list[str]
    Table: str
    Database: str
    PartitionKeys: NotRequired[list[list[str]]]
    AdditionalOptions: NotRequired[dict[str, str]]
    SchemaChangePolicy: NotRequired[CatalogSchemaChangePolicyTypeDef]
    AutoDataQuality: NotRequired[AutoDataQualityTypeDef]
    OutputSchemas: NotRequired[list[GlueSchemaOutputTypeDef]]


class S3DeltaSourceOutputTypeDef(TypedDict):
    Name: str
    Paths: list[str]
    AdditionalDeltaOptions: NotRequired[dict[str, str]]
    AdditionalOptions: NotRequired[S3DirectSourceAdditionalOptionsTypeDef]
    OutputSchemas: NotRequired[list[GlueSchemaOutputTypeDef]]


class S3DirectTargetOutputTypeDef(TypedDict):
    Name: str
    Inputs: list[str]
    Path: str
    Format: TargetFormatType
    PartitionKeys: NotRequired[list[list[str]]]
    Compression: NotRequired[str]
    NumberTargetPartitions: NotRequired[str]
    SchemaChangePolicy: NotRequired[DirectSchemaChangePolicyTypeDef]
    AutoDataQuality: NotRequired[AutoDataQualityTypeDef]
    OutputSchemas: NotRequired[list[GlueSchemaOutputTypeDef]]


class S3ExcelSourceOutputTypeDef(TypedDict):
    Name: str
    Paths: list[str]
    CompressionType: NotRequired[ParquetCompressionTypeType]
    Exclusions: NotRequired[list[str]]
    GroupSize: NotRequired[str]
    GroupFiles: NotRequired[str]
    Recurse: NotRequired[bool]
    MaxBand: NotRequired[int]
    MaxFilesInBand: NotRequired[int]
    AdditionalOptions: NotRequired[S3DirectSourceAdditionalOptionsTypeDef]
    NumberRows: NotRequired[int]
    SkipFooter: NotRequired[int]
    OutputSchemas: NotRequired[list[GlueSchemaOutputTypeDef]]


class S3HudiCatalogTargetOutputTypeDef(TypedDict):
    Name: str
    Inputs: list[str]
    Table: str
    Database: str
    AdditionalOptions: dict[str, str]
    PartitionKeys: NotRequired[list[list[str]]]
    SchemaChangePolicy: NotRequired[CatalogSchemaChangePolicyTypeDef]
    AutoDataQuality: NotRequired[AutoDataQualityTypeDef]
    OutputSchemas: NotRequired[list[GlueSchemaOutputTypeDef]]


class S3HudiSourceOutputTypeDef(TypedDict):
    Name: str
    Paths: list[str]
    AdditionalHudiOptions: NotRequired[dict[str, str]]
    AdditionalOptions: NotRequired[S3DirectSourceAdditionalOptionsTypeDef]
    OutputSchemas: NotRequired[list[GlueSchemaOutputTypeDef]]


class S3HyperDirectTargetOutputTypeDef(TypedDict):
    Name: str
    Inputs: list[str]
    Path: str
    Format: NotRequired[TargetFormatType]
    PartitionKeys: NotRequired[list[list[str]]]
    Compression: NotRequired[Literal["uncompressed"]]
    SchemaChangePolicy: NotRequired[DirectSchemaChangePolicyTypeDef]
    AutoDataQuality: NotRequired[AutoDataQualityTypeDef]
    OutputSchemas: NotRequired[list[GlueSchemaOutputTypeDef]]


class S3IcebergDirectTargetOutputTypeDef(TypedDict):
    Name: str
    Inputs: list[str]
    Path: str
    Format: TargetFormatType
    Compression: IcebergTargetCompressionTypeType
    PartitionKeys: NotRequired[list[list[str]]]
    AdditionalOptions: NotRequired[dict[str, str]]
    SchemaChangePolicy: NotRequired[DirectSchemaChangePolicyTypeDef]
    AutoDataQuality: NotRequired[AutoDataQualityTypeDef]
    NumberTargetPartitions: NotRequired[str]
    OutputSchemas: NotRequired[list[GlueSchemaOutputTypeDef]]


class S3JsonSourceOutputTypeDef(TypedDict):
    Name: str
    Paths: list[str]
    CompressionType: NotRequired[CompressionTypeType]
    Exclusions: NotRequired[list[str]]
    GroupSize: NotRequired[str]
    GroupFiles: NotRequired[str]
    Recurse: NotRequired[bool]
    MaxBand: NotRequired[int]
    MaxFilesInBand: NotRequired[int]
    AdditionalOptions: NotRequired[S3DirectSourceAdditionalOptionsTypeDef]
    JsonPath: NotRequired[str]
    Multiline: NotRequired[bool]
    OutputSchemas: NotRequired[list[GlueSchemaOutputTypeDef]]


class S3ParquetSourceOutputTypeDef(TypedDict):
    Name: str
    Paths: list[str]
    CompressionType: NotRequired[ParquetCompressionTypeType]
    Exclusions: NotRequired[list[str]]
    GroupSize: NotRequired[str]
    GroupFiles: NotRequired[str]
    Recurse: NotRequired[bool]
    MaxBand: NotRequired[int]
    MaxFilesInBand: NotRequired[int]
    AdditionalOptions: NotRequired[S3DirectSourceAdditionalOptionsTypeDef]
    OutputSchemas: NotRequired[list[GlueSchemaOutputTypeDef]]


class SnowflakeSourceOutputTypeDef(TypedDict):
    Name: str
    Data: SnowflakeNodeDataOutputTypeDef
    OutputSchemas: NotRequired[list[GlueSchemaOutputTypeDef]]


class SparkConnectorSourceOutputTypeDef(TypedDict):
    Name: str
    ConnectionName: str
    ConnectorName: str
    ConnectionType: str
    AdditionalOptions: NotRequired[dict[str, str]]
    OutputSchemas: NotRequired[list[GlueSchemaOutputTypeDef]]


class SparkConnectorTargetOutputTypeDef(TypedDict):
    Name: str
    Inputs: list[str]
    ConnectionName: str
    ConnectorName: str
    ConnectionType: str
    AdditionalOptions: NotRequired[dict[str, str]]
    OutputSchemas: NotRequired[list[GlueSchemaOutputTypeDef]]


class SparkSQLOutputTypeDef(TypedDict):
    Name: str
    Inputs: list[str]
    SqlQuery: str
    SqlAliases: list[SqlAliasTypeDef]
    OutputSchemas: NotRequired[list[GlueSchemaOutputTypeDef]]


class AthenaConnectorSourceTypeDef(TypedDict):
    Name: str
    ConnectionName: str
    ConnectorName: str
    ConnectionType: str
    SchemaName: str
    ConnectionTable: NotRequired[str]
    OutputSchemas: NotRequired[Sequence[GlueSchemaTypeDef]]


class CatalogDeltaSourceTypeDef(TypedDict):
    Name: str
    Database: str
    Table: str
    AdditionalDeltaOptions: NotRequired[Mapping[str, str]]
    OutputSchemas: NotRequired[Sequence[GlueSchemaTypeDef]]


class CatalogHudiSourceTypeDef(TypedDict):
    Name: str
    Database: str
    Table: str
    AdditionalHudiOptions: NotRequired[Mapping[str, str]]
    OutputSchemas: NotRequired[Sequence[GlueSchemaTypeDef]]


class CatalogIcebergSourceTypeDef(TypedDict):
    Name: str
    Database: str
    Table: str
    AdditionalIcebergOptions: NotRequired[Mapping[str, str]]
    OutputSchemas: NotRequired[Sequence[GlueSchemaTypeDef]]


class CatalogSourceTypeDef(TypedDict):
    Name: str
    Database: str
    Table: str
    PartitionPredicate: NotRequired[str]
    OutputSchemas: NotRequired[Sequence[GlueSchemaTypeDef]]


class ConnectorDataSourceTypeDef(TypedDict):
    Name: str
    ConnectionType: str
    Data: Mapping[str, str]
    OutputSchemas: NotRequired[Sequence[GlueSchemaTypeDef]]


class CustomCodeTypeDef(TypedDict):
    Name: str
    Inputs: Sequence[str]
    Code: str
    ClassName: str
    OutputSchemas: NotRequired[Sequence[GlueSchemaTypeDef]]


class DirectJDBCSourceTypeDef(TypedDict):
    Name: str
    Database: str
    Table: str
    ConnectionName: str
    ConnectionType: JDBCConnectionTypeType
    RedshiftTmpDir: NotRequired[str]
    OutputSchemas: NotRequired[Sequence[GlueSchemaTypeDef]]


GlueSchemaUnionTypeDef = Union[GlueSchemaTypeDef, GlueSchemaOutputTypeDef]


class JDBCConnectorTargetTypeDef(TypedDict):
    Name: str
    Inputs: Sequence[str]
    ConnectionName: str
    ConnectionTable: str
    ConnectorName: str
    ConnectionType: str
    AdditionalOptions: NotRequired[Mapping[str, str]]
    OutputSchemas: NotRequired[Sequence[GlueSchemaTypeDef]]


class S3CatalogDeltaSourceTypeDef(TypedDict):
    Name: str
    Database: str
    Table: str
    AdditionalDeltaOptions: NotRequired[Mapping[str, str]]
    OutputSchemas: NotRequired[Sequence[GlueSchemaTypeDef]]


class S3CatalogHudiSourceTypeDef(TypedDict):
    Name: str
    Database: str
    Table: str
    AdditionalHudiOptions: NotRequired[Mapping[str, str]]
    OutputSchemas: NotRequired[Sequence[GlueSchemaTypeDef]]


class S3CatalogIcebergSourceTypeDef(TypedDict):
    Name: str
    Database: str
    Table: str
    AdditionalIcebergOptions: NotRequired[Mapping[str, str]]
    OutputSchemas: NotRequired[Sequence[GlueSchemaTypeDef]]


class S3CsvSourceTypeDef(TypedDict):
    Name: str
    Paths: Sequence[str]
    Separator: SeparatorType
    QuoteChar: QuoteCharType
    CompressionType: NotRequired[CompressionTypeType]
    Exclusions: NotRequired[Sequence[str]]
    GroupSize: NotRequired[str]
    GroupFiles: NotRequired[str]
    Recurse: NotRequired[bool]
    MaxBand: NotRequired[int]
    MaxFilesInBand: NotRequired[int]
    AdditionalOptions: NotRequired[S3DirectSourceAdditionalOptionsTypeDef]
    Escaper: NotRequired[str]
    Multiline: NotRequired[bool]
    WithHeader: NotRequired[bool]
    WriteHeader: NotRequired[bool]
    SkipFirst: NotRequired[bool]
    OptimizePerformance: NotRequired[bool]
    OutputSchemas: NotRequired[Sequence[GlueSchemaTypeDef]]


class S3DeltaCatalogTargetTypeDef(TypedDict):
    Name: str
    Inputs: Sequence[str]
    Table: str
    Database: str
    PartitionKeys: NotRequired[Sequence[Sequence[str]]]
    AdditionalOptions: NotRequired[Mapping[str, str]]
    SchemaChangePolicy: NotRequired[CatalogSchemaChangePolicyTypeDef]
    AutoDataQuality: NotRequired[AutoDataQualityTypeDef]
    OutputSchemas: NotRequired[Sequence[GlueSchemaTypeDef]]


class S3DeltaSourceTypeDef(TypedDict):
    Name: str
    Paths: Sequence[str]
    AdditionalDeltaOptions: NotRequired[Mapping[str, str]]
    AdditionalOptions: NotRequired[S3DirectSourceAdditionalOptionsTypeDef]
    OutputSchemas: NotRequired[Sequence[GlueSchemaTypeDef]]


class S3DirectTargetTypeDef(TypedDict):
    Name: str
    Inputs: Sequence[str]
    Path: str
    Format: TargetFormatType
    PartitionKeys: NotRequired[Sequence[Sequence[str]]]
    Compression: NotRequired[str]
    NumberTargetPartitions: NotRequired[str]
    SchemaChangePolicy: NotRequired[DirectSchemaChangePolicyTypeDef]
    AutoDataQuality: NotRequired[AutoDataQualityTypeDef]
    OutputSchemas: NotRequired[Sequence[GlueSchemaTypeDef]]


class S3ExcelSourceTypeDef(TypedDict):
    Name: str
    Paths: Sequence[str]
    CompressionType: NotRequired[ParquetCompressionTypeType]
    Exclusions: NotRequired[Sequence[str]]
    GroupSize: NotRequired[str]
    GroupFiles: NotRequired[str]
    Recurse: NotRequired[bool]
    MaxBand: NotRequired[int]
    MaxFilesInBand: NotRequired[int]
    AdditionalOptions: NotRequired[S3DirectSourceAdditionalOptionsTypeDef]
    NumberRows: NotRequired[int]
    SkipFooter: NotRequired[int]
    OutputSchemas: NotRequired[Sequence[GlueSchemaTypeDef]]


class S3HudiCatalogTargetTypeDef(TypedDict):
    Name: str
    Inputs: Sequence[str]
    Table: str
    Database: str
    AdditionalOptions: Mapping[str, str]
    PartitionKeys: NotRequired[Sequence[Sequence[str]]]
    SchemaChangePolicy: NotRequired[CatalogSchemaChangePolicyTypeDef]
    AutoDataQuality: NotRequired[AutoDataQualityTypeDef]
    OutputSchemas: NotRequired[Sequence[GlueSchemaTypeDef]]


class S3HudiSourceTypeDef(TypedDict):
    Name: str
    Paths: Sequence[str]
    AdditionalHudiOptions: NotRequired[Mapping[str, str]]
    AdditionalOptions: NotRequired[S3DirectSourceAdditionalOptionsTypeDef]
    OutputSchemas: NotRequired[Sequence[GlueSchemaTypeDef]]


class S3IcebergDirectTargetTypeDef(TypedDict):
    Name: str
    Inputs: Sequence[str]
    Path: str
    Format: TargetFormatType
    Compression: IcebergTargetCompressionTypeType
    PartitionKeys: NotRequired[Sequence[Sequence[str]]]
    AdditionalOptions: NotRequired[Mapping[str, str]]
    SchemaChangePolicy: NotRequired[DirectSchemaChangePolicyTypeDef]
    AutoDataQuality: NotRequired[AutoDataQualityTypeDef]
    NumberTargetPartitions: NotRequired[str]
    OutputSchemas: NotRequired[Sequence[GlueSchemaTypeDef]]


class S3JsonSourceTypeDef(TypedDict):
    Name: str
    Paths: Sequence[str]
    CompressionType: NotRequired[CompressionTypeType]
    Exclusions: NotRequired[Sequence[str]]
    GroupSize: NotRequired[str]
    GroupFiles: NotRequired[str]
    Recurse: NotRequired[bool]
    MaxBand: NotRequired[int]
    MaxFilesInBand: NotRequired[int]
    AdditionalOptions: NotRequired[S3DirectSourceAdditionalOptionsTypeDef]
    JsonPath: NotRequired[str]
    Multiline: NotRequired[bool]
    OutputSchemas: NotRequired[Sequence[GlueSchemaTypeDef]]


class S3ParquetSourceTypeDef(TypedDict):
    Name: str
    Paths: Sequence[str]
    CompressionType: NotRequired[ParquetCompressionTypeType]
    Exclusions: NotRequired[Sequence[str]]
    GroupSize: NotRequired[str]
    GroupFiles: NotRequired[str]
    Recurse: NotRequired[bool]
    MaxBand: NotRequired[int]
    MaxFilesInBand: NotRequired[int]
    AdditionalOptions: NotRequired[S3DirectSourceAdditionalOptionsTypeDef]
    OutputSchemas: NotRequired[Sequence[GlueSchemaTypeDef]]


class SparkConnectorSourceTypeDef(TypedDict):
    Name: str
    ConnectionName: str
    ConnectorName: str
    ConnectionType: str
    AdditionalOptions: NotRequired[Mapping[str, str]]
    OutputSchemas: NotRequired[Sequence[GlueSchemaTypeDef]]


class SparkConnectorTargetTypeDef(TypedDict):
    Name: str
    Inputs: Sequence[str]
    ConnectionName: str
    ConnectorName: str
    ConnectionType: str
    AdditionalOptions: NotRequired[Mapping[str, str]]
    OutputSchemas: NotRequired[Sequence[GlueSchemaTypeDef]]


class SparkSQLTypeDef(TypedDict):
    Name: str
    Inputs: Sequence[str]
    SqlQuery: str
    SqlAliases: Sequence[SqlAliasTypeDef]
    OutputSchemas: NotRequired[Sequence[GlueSchemaTypeDef]]


class DataSourceTypeDef(TypedDict):
    GlueTable: NotRequired[GlueTableUnionTypeDef]
    DataQualityGlueTable: NotRequired[DataQualityGlueTableUnionTypeDef]


IcebergPartitionSpecUnionTypeDef = Union[
    IcebergPartitionSpecTypeDef, IcebergPartitionSpecOutputTypeDef
]


class TableOptimizerConfigurationTypeDef(TypedDict):
    roleArn: NotRequired[str]
    enabled: NotRequired[bool]
    vpcConfiguration: NotRequired[TableOptimizerVpcConfigurationTypeDef]
    compactionConfiguration: NotRequired[CompactionConfigurationTypeDef]
    retentionConfiguration: NotRequired[RetentionConfigurationTypeDef]
    orphanFileDeletionConfiguration: NotRequired[OrphanFileDeletionConfigurationTypeDef]


class TableOptimizerRunTypeDef(TypedDict):
    eventType: NotRequired[TableOptimizerEventTypeType]
    startTimestamp: NotRequired[datetime]
    endTimestamp: NotRequired[datetime]
    metrics: NotRequired[RunMetricsTypeDef]
    error: NotRequired[str]
    compactionMetrics: NotRequired[CompactionMetricsTypeDef]
    compactionStrategy: NotRequired[CompactionStrategyType]
    retentionMetrics: NotRequired[RetentionMetricsTypeDef]
    orphanFileDeletionMetrics: NotRequired[OrphanFileDeletionMetricsTypeDef]


class IcebergTableMetadataTypeDef(TypedDict):
    FormatVersion: NotRequired[str]
    TableUuid: NotRequired[str]
    Location: NotRequired[str]
    Properties: NotRequired[dict[str, str]]
    Schemas: NotRequired[list[IcebergSchemaOutputTypeDef]]
    CurrentSchemaId: NotRequired[int]
    LastColumnId: NotRequired[int]
    PartitionSpecs: NotRequired[list[IcebergPartitionSpecOutputTypeDef]]
    DefaultSpecId: NotRequired[int]
    LastPartitionId: NotRequired[int]
    SortOrders: NotRequired[list[IcebergSortOrderOutputTypeDef]]
    DefaultSortOrderId: NotRequired[int]


IcebergSortOrderUnionTypeDef = Union[IcebergSortOrderTypeDef, IcebergSortOrderOutputTypeDef]
IcebergSchemaTypeDef = TypedDict(
    "IcebergSchemaTypeDef",
    {
        "Fields": Sequence[IcebergStructFieldUnionTypeDef],
        "SchemaId": NotRequired[int],
        "IdentifierFieldIds": NotRequired[Sequence[int]],
        "Type": NotRequired[Literal["struct"]],
    },
)


class CreateIntegrationRequestTypeDef(TypedDict):
    IntegrationName: str
    SourceArn: str
    TargetArn: str
    Description: NotRequired[str]
    DataFilter: NotRequired[str]
    KmsKeyId: NotRequired[str]
    AdditionalEncryptionContext: NotRequired[Mapping[str, str]]
    Tags: NotRequired[Sequence[TagTypeDef]]
    IntegrationConfig: NotRequired[IntegrationConfigUnionTypeDef]


class ModifyIntegrationRequestTypeDef(TypedDict):
    IntegrationIdentifier: str
    Description: NotRequired[str]
    DataFilter: NotRequired[str]
    IntegrationConfig: NotRequired[IntegrationConfigUnionTypeDef]
    IntegrationName: NotRequired[str]


class GetIntegrationTablePropertiesResponseTypeDef(TypedDict):
    ResourceArn: str
    TableName: str
    SourceTableConfig: SourceTableConfigOutputTypeDef
    TargetTableConfig: TargetTableConfigOutputTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


class IntegrationTablePropertiesTypeDef(TypedDict):
    ResourceArn: str
    TableName: str
    SourceTableConfig: NotRequired[SourceTableConfigOutputTypeDef]
    TargetTableConfig: NotRequired[TargetTableConfigOutputTypeDef]


TargetTableConfigUnionTypeDef = Union[TargetTableConfigTypeDef, TargetTableConfigOutputTypeDef]


class JDBCConnectorSourceTypeDef(TypedDict):
    Name: str
    ConnectionName: str
    ConnectorName: str
    ConnectionType: str
    AdditionalOptions: NotRequired[JDBCConnectorOptionsUnionTypeDef]
    ConnectionTable: NotRequired[str]
    Query: NotRequired[str]
    OutputSchemas: NotRequired[Sequence[GlueSchemaTypeDef]]


class GetJobRunResponseTypeDef(TypedDict):
    JobRun: JobRunTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


class GetJobRunsResponseTypeDef(TypedDict):
    JobRuns: list[JobRunTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class JobNodeDetailsTypeDef(TypedDict):
    JobRuns: NotRequired[list[JobRunTypeDef]]


class JoinTypeDef(TypedDict):
    Name: str
    Inputs: Sequence[str]
    JoinType: JoinTypeType
    Columns: Sequence[JoinColumnUnionTypeDef]


class GetMLTaskRunResponseTypeDef(TypedDict):
    TransformId: str
    TaskRunId: str
    Status: TaskStatusTypeType
    LogGroupName: str
    Properties: TaskRunPropertiesTypeDef
    ErrorString: str
    StartedOn: datetime
    LastModifiedOn: datetime
    CompletedOn: datetime
    ExecutionTime: int
    ResponseMetadata: ResponseMetadataTypeDef


class TaskRunTypeDef(TypedDict):
    TransformId: NotRequired[str]
    TaskRunId: NotRequired[str]
    Status: NotRequired[TaskStatusTypeType]
    LogGroupName: NotRequired[str]
    Properties: NotRequired[TaskRunPropertiesTypeDef]
    ErrorString: NotRequired[str]
    StartedOn: NotRequired[datetime]
    LastModifiedOn: NotRequired[datetime]
    CompletedOn: NotRequired[datetime]
    ExecutionTime: NotRequired[int]


class CreateMLTransformRequestTypeDef(TypedDict):
    Name: str
    InputRecordTables: Sequence[GlueTableUnionTypeDef]
    Parameters: TransformParametersTypeDef
    Role: str
    Description: NotRequired[str]
    GlueVersion: NotRequired[str]
    MaxCapacity: NotRequired[float]
    WorkerType: NotRequired[WorkerTypeType]
    NumberOfWorkers: NotRequired[int]
    Timeout: NotRequired[int]
    MaxRetries: NotRequired[int]
    Tags: NotRequired[Mapping[str, str]]
    TransformEncryption: NotRequired[TransformEncryptionTypeDef]


ApplyMappingTypeDef = TypedDict(
    "ApplyMappingTypeDef",
    {
        "Name": str,
        "Inputs": Sequence[str],
        "Mapping": Sequence[MappingUnionTypeDef],
    },
)


class QuerySchemaVersionMetadataResponseTypeDef(TypedDict):
    MetadataInfoMap: dict[str, MetadataInfoTypeDef]
    SchemaVersionId: str
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class AuthenticationConfigurationTypeDef(TypedDict):
    AuthenticationType: NotRequired[AuthenticationTypeType]
    SecretArn: NotRequired[str]
    KmsKeyArn: NotRequired[str]
    CredentialBrokerProperties: NotRequired[CredentialBrokerPropertiesOutputTypeDef]
    OAuth2Properties: NotRequired[OAuth2PropertiesTypeDef]


class AuthenticationConfigurationInputTypeDef(TypedDict):
    AuthenticationType: NotRequired[AuthenticationTypeType]
    OAuth2Properties: NotRequired[OAuth2PropertiesInputTypeDef]
    SecretArn: NotRequired[str]
    KmsKeyArn: NotRequired[str]
    CredentialBrokerProperties: NotRequired[CredentialBrokerPropertiesUnionTypeDef]
    BasicAuthenticationCredentials: NotRequired[BasicAuthenticationCredentialsTypeDef]
    CustomAuthenticationCredentials: NotRequired[Mapping[str, str]]


class BatchDeletePartitionRequestTypeDef(TypedDict):
    DatabaseName: str
    TableName: str
    PartitionsToDelete: Sequence[PartitionValueListUnionTypeDef]
    CatalogId: NotRequired[str]


class BatchGetPartitionRequestTypeDef(TypedDict):
    DatabaseName: str
    TableName: str
    PartitionsToGet: Sequence[PartitionValueListUnionTypeDef]
    CatalogId: NotRequired[str]
    AuditContext: NotRequired[AuditContextTypeDef]
    QuerySessionContext: NotRequired[QuerySessionContextTypeDef]


class RecipeOutputTypeDef(TypedDict):
    Name: str
    Inputs: list[str]
    RecipeReference: NotRequired[RecipeReferenceTypeDef]
    RecipeSteps: NotRequired[list[RecipeStepOutputTypeDef]]


class RecipeStepTypeDef(TypedDict):
    Action: RecipeActionUnionTypeDef
    ConditionExpressions: NotRequired[Sequence[ConditionExpressionTypeDef]]


class GetUserDefinedFunctionResponseTypeDef(TypedDict):
    UserDefinedFunction: UserDefinedFunctionTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


class GetUserDefinedFunctionsResponseTypeDef(TypedDict):
    UserDefinedFunctions: list[UserDefinedFunctionTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class SearchFilterClausePaginatorTypeDef(TypedDict):
    AndAllFilters: NotRequired[Sequence[Mapping[str, Any]]]
    OrAnyFilters: NotRequired[Sequence[Mapping[str, Any]]]
    AttributeFilter: NotRequired[SearchAttributeFilterTypeDef]
    MapFilter: NotRequired[SearchMapFilterTypeDef]


class SearchFilterClauseTypeDef(TypedDict):
    AndAllFilters: NotRequired[Sequence[Mapping[str, Any]]]
    OrAnyFilters: NotRequired[Sequence[Mapping[str, Any]]]
    AttributeFilter: NotRequired[SearchAttributeFilterTypeDef]
    MapFilter: NotRequired[SearchMapFilterTypeDef]


class StorageDescriptorTypeDef(TypedDict):
    Columns: NotRequired[Sequence[ColumnUnionTypeDef]]
    Location: NotRequired[str]
    AdditionalLocations: NotRequired[Sequence[str]]
    InputFormat: NotRequired[str]
    OutputFormat: NotRequired[str]
    Compressed: NotRequired[bool]
    NumberOfBuckets: NotRequired[int]
    SerdeInfo: NotRequired[SerDeInfoUnionTypeDef]
    BucketColumns: NotRequired[Sequence[str]]
    SortColumns: NotRequired[Sequence[OrderTypeDef]]
    Parameters: NotRequired[Mapping[str, str]]
    SkewedInfo: NotRequired[SkewedInfoUnionTypeDef]
    StoredAsSubDirectories: NotRequired[bool]
    SchemaReference: NotRequired[SchemaReferenceTypeDef]


class StatementTypeDef(TypedDict):
    Id: NotRequired[int]
    Code: NotRequired[str]
    State: NotRequired[StatementStateType]
    Output: NotRequired[StatementOutputTypeDef]
    Progress: NotRequired[float]
    StartedOn: NotRequired[int]
    CompletedOn: NotRequired[int]


class ListDataQualityStatisticAnnotationsResponseTypeDef(TypedDict):
    Annotations: list[StatisticAnnotationTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class ListDataQualityStatisticsResponseTypeDef(TypedDict):
    Statistics: list[StatisticSummaryOutputTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class DynamicTransformTypeDef(TypedDict):
    Name: str
    TransformName: str
    Inputs: Sequence[str]
    FunctionName: str
    Path: str
    Parameters: NotRequired[Sequence[TransformConfigParameterUnionTypeDef]]
    Version: NotRequired[str]
    OutputSchemas: NotRequired[Sequence[GlueSchemaTypeDef]]


class RedshiftTargetTypeDef(TypedDict):
    Name: str
    Inputs: Sequence[str]
    Database: str
    Table: str
    RedshiftTmpDir: NotRequired[str]
    TmpDirIAMRole: NotRequired[str]
    UpsertRedshiftOptions: NotRequired[UpsertRedshiftTargetOptionsUnionTypeDef]


AggregateUnionTypeDef = Union[AggregateTypeDef, AggregateOutputTypeDef]


class AmazonRedshiftSourceTypeDef(TypedDict):
    Name: NotRequired[str]
    Data: NotRequired[AmazonRedshiftNodeDataUnionTypeDef]


class AmazonRedshiftTargetTypeDef(TypedDict):
    Name: NotRequired[str]
    Data: NotRequired[AmazonRedshiftNodeDataUnionTypeDef]
    Inputs: NotRequired[Sequence[str]]


class SnowflakeSourceTypeDef(TypedDict):
    Name: str
    Data: SnowflakeNodeDataUnionTypeDef
    OutputSchemas: NotRequired[Sequence[GlueSchemaTypeDef]]


class SnowflakeTargetTypeDef(TypedDict):
    Name: str
    Data: SnowflakeNodeDataUnionTypeDef
    Inputs: NotRequired[Sequence[str]]


class GetPartitionIndexesResponseTypeDef(TypedDict):
    PartitionIndexDescriptorList: list[PartitionIndexDescriptorTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class SyncConfigurationTypeDef(TypedDict):
    RoleArn: str
    AssetsSyncConfiguration: NotRequired[AssetsSyncConfigurationTypeDef]
    LineageSyncConfiguration: NotRequired[LineageSyncConfigurationTypeDef]


class TableStatusPaginatorTypeDef(TypedDict):
    RequestedBy: NotRequired[str]
    UpdatedBy: NotRequired[str]
    RequestTime: NotRequired[datetime]
    UpdateTime: NotRequired[datetime]
    Action: NotRequired[ResourceActionType]
    State: NotRequired[ResourceStateType]
    Error: NotRequired[ErrorDetailTypeDef]
    Details: NotRequired[StatusDetailsPaginatorTypeDef]


class TableStatusTypeDef(TypedDict):
    RequestedBy: NotRequired[str]
    UpdatedBy: NotRequired[str]
    RequestTime: NotRequired[datetime]
    UpdateTime: NotRequired[datetime]
    Action: NotRequired[ResourceActionType]
    State: NotRequired[ResourceStateType]
    Error: NotRequired[ErrorDetailTypeDef]
    Details: NotRequired[StatusDetailsTypeDef]


class DecimalColumnStatisticsDataTypeDef(TypedDict):
    NumberOfNulls: int
    NumberOfDistinctValues: int
    MinimumValue: NotRequired[DecimalNumberUnionTypeDef]
    MaximumValue: NotRequired[DecimalNumberUnionTypeDef]


class DataQualityEvaluationConfigAdditionalRunOptionsTypeDef(TypedDict):
    CloudWatchMetricsEnabled: NotRequired[bool]
    ResultsS3Prefix: NotRequired[str]
    CompositeRuleEvaluationMethod: NotRequired[DQCompositeRuleEvaluationMethodType]
    RowLevelResults: NotRequired[RowLevelResultsOptionsTypeDef]
    ProfilingResults: NotRequired[ProfilingResultsOptionsTypeDef]
    ObservationScope: NotRequired[ObservationConfigurationType]
    ObservationMode: NotRequired[ObservationModeType]
    DataQualityRuleResults: NotRequired[DataQualityRuleResultsOptionsTypeDef]
    ObservationResults: NotRequired[ObservationResultsOptionsTypeDef]
    CustomLogGroupPrefix: NotRequired[str]


class DataQualityEvaluationRunAdditionalRunOptionsTypeDef(TypedDict):
    CloudWatchMetricsEnabled: NotRequired[bool]
    ResultsS3Prefix: NotRequired[str]
    CompositeRuleEvaluationMethod: NotRequired[DQCompositeRuleEvaluationMethodType]
    CustomLogGroupPrefix: NotRequired[str]
    RowLevelResults: NotRequired[RowLevelResultsOptionsTypeDef]
    ProfilingResults: NotRequired[ProfilingResultsOptionsTypeDef]
    ObservationScope: NotRequired[ObservationConfigurationType]
    ObservationMode: NotRequired[ObservationModeType]
    DataQualityRuleResults: NotRequired[DataQualityRuleResultsOptionsTypeDef]
    ObservationResults: NotRequired[ObservationResultsOptionsTypeDef]


class CreateScriptRequestTypeDef(TypedDict):
    DagNodes: NotRequired[Sequence[CodeGenNodeUnionTypeDef]]
    DagEdges: NotRequired[Sequence[CodeGenEdgeTypeDef]]
    Language: NotRequired[LanguageType]


class CatalogKafkaSourceTypeDef(TypedDict):
    Name: str
    Table: str
    Database: str
    WindowSize: NotRequired[int]
    DetectSchema: NotRequired[bool]
    StreamingOptions: NotRequired[KafkaStreamingSourceOptionsUnionTypeDef]
    DataPreviewOptions: NotRequired[StreamingDataPreviewOptionsTypeDef]


class DirectKafkaSourceTypeDef(TypedDict):
    Name: str
    StreamingOptions: NotRequired[KafkaStreamingSourceOptionsUnionTypeDef]
    WindowSize: NotRequired[int]
    DetectSchema: NotRequired[bool]
    DataPreviewOptions: NotRequired[StreamingDataPreviewOptionsTypeDef]


class CatalogKinesisSourceTypeDef(TypedDict):
    Name: str
    Table: str
    Database: str
    WindowSize: NotRequired[int]
    DetectSchema: NotRequired[bool]
    StreamingOptions: NotRequired[KinesisStreamingSourceOptionsUnionTypeDef]
    DataPreviewOptions: NotRequired[StreamingDataPreviewOptionsTypeDef]


class DirectKinesisSourceTypeDef(TypedDict):
    Name: str
    WindowSize: NotRequired[int]
    DetectSchema: NotRequired[bool]
    StreamingOptions: NotRequired[KinesisStreamingSourceOptionsUnionTypeDef]
    DataPreviewOptions: NotRequired[StreamingDataPreviewOptionsTypeDef]


class UserDefinedFunctionInputTypeDef(TypedDict):
    FunctionName: NotRequired[str]
    ClassName: NotRequired[str]
    OwnerName: NotRequired[str]
    FunctionType: NotRequired[FunctionTypeType]
    OwnerType: NotRequired[PrincipalTypeType]
    ResourceUris: NotRequired[Sequence[ResourceUriUnionTypeDef]]
    ArtifactLocation: NotRequired[str]
    GovernanceMode: NotRequired[GovernanceModeType]


class StatisticSummaryTypeDef(TypedDict):
    StatisticId: NotRequired[str]
    ProfileId: NotRequired[str]
    RunIdentifier: NotRequired[RunIdentifierTypeDef]
    StatisticName: NotRequired[str]
    DoubleValue: NotRequired[float]
    DistributionValue: NotRequired[DistributionDataUnionTypeDef]
    EvaluationLevel: NotRequired[StatisticEvaluationLevelType]
    ColumnsReferenced: NotRequired[Sequence[str]]
    ReferencedDatasets: NotRequired[Sequence[str]]
    StatisticProperties: NotRequired[Mapping[str, str]]
    RecordedOn: NotRequired[TimestampTypeDef]
    InclusionAnnotation: NotRequired[TimestampedInclusionAnnotationUnionTypeDef]


class BatchGetTriggersResponseTypeDef(TypedDict):
    Triggers: list[TriggerTypeDef]
    TriggersNotFound: list[str]
    ResponseMetadata: ResponseMetadataTypeDef


class GetTriggerResponseTypeDef(TypedDict):
    Trigger: TriggerTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


class GetTriggersResponseTypeDef(TypedDict):
    Triggers: list[TriggerTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class TriggerNodeDetailsTypeDef(TypedDict):
    Trigger: NotRequired[TriggerTypeDef]


class UpdateTriggerResponseTypeDef(TypedDict):
    Trigger: TriggerTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


CreateTriggerRequestTypeDef = TypedDict(
    "CreateTriggerRequestTypeDef",
    {
        "Name": str,
        "Type": TriggerTypeType,
        "Actions": Sequence[ActionUnionTypeDef],
        "WorkflowName": NotRequired[str],
        "Schedule": NotRequired[str],
        "Predicate": NotRequired[PredicateUnionTypeDef],
        "Description": NotRequired[str],
        "StartOnCreation": NotRequired[bool],
        "Tags": NotRequired[Mapping[str, str]],
        "EventBatchingCondition": NotRequired[EventBatchingConditionTypeDef],
    },
)


class TriggerUpdateTypeDef(TypedDict):
    Name: NotRequired[str]
    Description: NotRequired[str]
    Schedule: NotRequired[str]
    Actions: NotRequired[Sequence[ActionUnionTypeDef]]
    Predicate: NotRequired[PredicateUnionTypeDef]
    EventBatchingCondition: NotRequired[EventBatchingConditionTypeDef]


class CreateUsageProfileRequestTypeDef(TypedDict):
    Name: str
    Configuration: ProfileConfigurationUnionTypeDef
    Description: NotRequired[str]
    Tags: NotRequired[Mapping[str, str]]


class UpdateUsageProfileRequestTypeDef(TypedDict):
    Name: str
    Configuration: ProfileConfigurationUnionTypeDef
    Description: NotRequired[str]


class GetMLTransformResponseTypeDef(TypedDict):
    TransformId: str
    Name: str
    Description: str
    Status: TransformStatusTypeType
    CreatedOn: datetime
    LastModifiedOn: datetime
    InputRecordTables: list[GlueTableOutputTypeDef]
    Parameters: TransformParametersTypeDef
    EvaluationMetrics: EvaluationMetricsTypeDef
    LabelCount: int
    Schema: list[SchemaColumnTypeDef]
    Role: str
    GlueVersion: str
    MaxCapacity: float
    WorkerType: WorkerTypeType
    NumberOfWorkers: int
    Timeout: int
    MaxRetries: int
    TransformEncryption: TransformEncryptionTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


class MLTransformTypeDef(TypedDict):
    TransformId: NotRequired[str]
    Name: NotRequired[str]
    Description: NotRequired[str]
    Status: NotRequired[TransformStatusTypeType]
    CreatedOn: NotRequired[datetime]
    LastModifiedOn: NotRequired[datetime]
    InputRecordTables: NotRequired[list[GlueTableOutputTypeDef]]
    Parameters: NotRequired[TransformParametersTypeDef]
    EvaluationMetrics: NotRequired[EvaluationMetricsTypeDef]
    LabelCount: NotRequired[int]
    Schema: NotRequired[list[SchemaColumnTypeDef]]
    Role: NotRequired[str]
    GlueVersion: NotRequired[str]
    MaxCapacity: NotRequired[float]
    WorkerType: NotRequired[WorkerTypeType]
    NumberOfWorkers: NotRequired[int]
    Timeout: NotRequired[int]
    MaxRetries: NotRequired[int]
    TransformEncryption: NotRequired[TransformEncryptionTypeDef]


class ConnectorOAuth2PropertiesTypeDef(TypedDict):
    OAuth2GrantType: ConnectorOAuth2GrantTypeType
    ClientCredentialsProperties: NotRequired[ClientCredentialsPropertiesTypeDef]
    JWTBearerProperties: NotRequired[JWTBearerPropertiesTypeDef]
    AuthorizationCodeProperties: NotRequired[ConnectorAuthorizationCodePropertiesTypeDef]


class BatchGetCrawlersResponseTypeDef(TypedDict):
    Crawlers: list[CrawlerTypeDef]
    CrawlersNotFound: list[str]
    ResponseMetadata: ResponseMetadataTypeDef


class GetCrawlerResponseTypeDef(TypedDict):
    Crawler: CrawlerTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


class GetCrawlersResponseTypeDef(TypedDict):
    Crawlers: list[CrawlerTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class CreateCrawlerRequestTypeDef(TypedDict):
    Name: str
    Role: str
    Targets: CrawlerTargetsUnionTypeDef
    DatabaseName: NotRequired[str]
    Description: NotRequired[str]
    Schedule: NotRequired[str]
    Classifiers: NotRequired[Sequence[str]]
    TablePrefix: NotRequired[str]
    SchemaChangePolicy: NotRequired[SchemaChangePolicyTypeDef]
    RecrawlPolicy: NotRequired[RecrawlPolicyTypeDef]
    LineageConfiguration: NotRequired[LineageConfigurationTypeDef]
    LakeFormationConfiguration: NotRequired[LakeFormationConfigurationTypeDef]
    Configuration: NotRequired[str]
    CrawlerSecurityConfiguration: NotRequired[str]
    Tags: NotRequired[Mapping[str, str]]
    CatalogId: NotRequired[str]


class UpdateCrawlerRequestTypeDef(TypedDict):
    Name: str
    Role: NotRequired[str]
    DatabaseName: NotRequired[str]
    Description: NotRequired[str]
    Targets: NotRequired[CrawlerTargetsUnionTypeDef]
    Schedule: NotRequired[str]
    Classifiers: NotRequired[Sequence[str]]
    TablePrefix: NotRequired[str]
    SchemaChangePolicy: NotRequired[SchemaChangePolicyTypeDef]
    RecrawlPolicy: NotRequired[RecrawlPolicyTypeDef]
    LineageConfiguration: NotRequired[LineageConfigurationTypeDef]
    LakeFormationConfiguration: NotRequired[LakeFormationConfigurationTypeDef]
    Configuration: NotRequired[str]
    CrawlerSecurityConfiguration: NotRequired[str]
    CatalogId: NotRequired[str]


class GetDatabaseResponseTypeDef(TypedDict):
    Database: DatabaseTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


class GetDatabasesResponseTypeDef(TypedDict):
    DatabaseList: list[DatabaseTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class DatabaseInputTypeDef(TypedDict):
    Name: str
    Description: NotRequired[str]
    LocationUri: NotRequired[str]
    Parameters: NotRequired[Mapping[str, str]]
    CreateTableDefaultPermissions: NotRequired[Sequence[PrincipalPermissionsUnionTypeDef]]
    TargetDatabase: NotRequired[DatabaseIdentifierTypeDef]
    FederatedDatabase: NotRequired[FederatedDatabaseTypeDef]


class ListDataQualityEvaluationConfigsResponseTypeDef(TypedDict):
    DataQualityEvaluationConfigs: list[DataQualityEvaluationConfigListDetailsTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class DataQualityResultTypeDef(TypedDict):
    ResultId: NotRequired[str]
    EvaluationRunMode: NotRequired[DataQualityEvaluationRunModeType]
    DataQualityEvaluationConfig: NotRequired[str]
    ProfileId: NotRequired[str]
    Score: NotRequired[float]
    DataSource: NotRequired[DataSourceOutputTypeDef]
    RulesetName: NotRequired[str]
    EvaluationContext: NotRequired[str]
    StartedOn: NotRequired[datetime]
    CompletedOn: NotRequired[datetime]
    JobName: NotRequired[str]
    JobRunId: NotRequired[str]
    RulesetEvaluationRunId: NotRequired[str]
    RuleResults: NotRequired[list[DataQualityRuleResultOutputTypeDef]]
    AnalyzerResults: NotRequired[list[DataQualityAnalyzerResultOutputTypeDef]]
    Observations: NotRequired[list[DataQualityObservationOutputTypeDef]]
    AggregatedMetrics: NotRequired[DataQualityAggregatedMetricsTypeDef]


class DataQualityResultV2ItemTypeDef(TypedDict):
    ResultId: str
    EvaluationRunMode: NotRequired[DataQualityEvaluationRunModeType]
    DataQualityEvaluationConfig: NotRequired[str]
    DataSource: NotRequired[DataSourceOutputTypeDef]
    Dimensions: NotRequired[dict[str, str]]
    Tags: NotRequired[dict[str, str]]
    ExecutionStartedOn: NotRequired[datetime]
    ExecutionCompletedOn: NotRequired[datetime]
    ResultPublishedOn: NotRequired[datetime]
    Score: NotRequired[float]
    RuleResults: NotRequired[list[DataQualityRuleResultOutputTypeDef]]
    AnalyzerResults: NotRequired[list[DataQualityAnalyzerResultOutputTypeDef]]
    Observations: NotRequired[list[DataQualityObservationOutputTypeDef]]
    EvaluationContext: NotRequired[str]
    Descriptors: NotRequired[dict[str, str]]
    AggregatedMetrics: NotRequired[DataQualityAggregatedMetricsTypeDef]
    RulesetName: NotRequired[str]


class GetDataQualityResultResponseTypeDef(TypedDict):
    ResultId: str
    EvaluationRunMode: DataQualityEvaluationRunModeType
    DataQualityEvaluationConfig: str
    ProfileId: str
    Score: float
    DataSource: DataSourceOutputTypeDef
    RulesetName: str
    EvaluationContext: str
    StartedOn: datetime
    CompletedOn: datetime
    JobName: str
    JobRunId: str
    RulesetEvaluationRunId: str
    RuleResults: list[DataQualityRuleResultOutputTypeDef]
    AnalyzerResults: list[DataQualityAnalyzerResultOutputTypeDef]
    Observations: list[DataQualityObservationOutputTypeDef]
    AggregatedMetrics: DataQualityAggregatedMetricsTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


class GetDataQualityResultV2ResponseTypeDef(TypedDict):
    ResultId: str
    EvaluationRunMode: DataQualityEvaluationRunModeType
    DataQualityEvaluationConfig: str
    DataSource: DataSourceOutputTypeDef
    ProfileId: str
    Dimensions: dict[str, str]
    Tags: dict[str, str]
    ExecutionStartedOn: datetime
    ExecutionCompletedOn: datetime
    ResultPublishedOn: datetime
    Score: float
    RuleResults: list[DataQualityRuleResultOutputTypeDef]
    AnalyzerResults: list[DataQualityAnalyzerResultOutputTypeDef]
    Observations: list[DataQualityObservationOutputTypeDef]
    EvaluationContext: str
    Descriptors: dict[str, str]
    AggregatedMetrics: DataQualityAggregatedMetricsTypeDef
    RulesetName: str
    ResponseMetadata: ResponseMetadataTypeDef


class DataQualityObservationTypeDef(TypedDict):
    Description: NotRequired[str]
    MetricBasedObservation: NotRequired[MetricBasedObservationUnionTypeDef]


class ListDataQualityResultsResponseTypeDef(TypedDict):
    Results: list[DataQualityResultDescriptionTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class ListDataQualityResultsV2ResponseTypeDef(TypedDict):
    Results: list[DataQualityResultsV2DescriptionTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class ListDataQualityRuleRecommendationRunsResponseTypeDef(TypedDict):
    Runs: list[DataQualityRuleRecommendationRunDescriptionTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class ListDataQualityRulesetEvaluationRunsResponseTypeDef(TypedDict):
    Runs: list[DataQualityRulesetEvaluationRunDescriptionTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


DropNullFieldsUnionTypeDef = Union[DropNullFieldsTypeDef, DropNullFieldsOutputTypeDef]


class ColumnStatisticsOutputTypeDef(TypedDict):
    ColumnName: str
    ColumnType: str
    AnalyzedTime: datetime
    StatisticsData: ColumnStatisticsDataOutputTypeDef


class PartitionTypeDef(TypedDict):
    Values: NotRequired[list[str]]
    DatabaseName: NotRequired[str]
    TableName: NotRequired[str]
    CreationTime: NotRequired[datetime]
    LastAccessTime: NotRequired[datetime]
    StorageDescriptor: NotRequired[StorageDescriptorOutputTypeDef]
    Parameters: NotRequired[dict[str, str]]
    LastAnalyzedTime: NotRequired[datetime]
    CatalogId: NotRequired[str]


DataQualityAnalyzerResultUnionTypeDef = Union[
    DataQualityAnalyzerResultTypeDef, DataQualityAnalyzerResultOutputTypeDef
]


class GetSecurityConfigurationResponseTypeDef(TypedDict):
    SecurityConfiguration: SecurityConfigurationTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


class GetSecurityConfigurationsResponseTypeDef(TypedDict):
    SecurityConfigurations: list[SecurityConfigurationTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class CreateSecurityConfigurationRequestTypeDef(TypedDict):
    Name: str
    EncryptionConfiguration: EncryptionConfigurationUnionTypeDef


class PaginationConfigurationTypeDef(TypedDict):
    CursorConfiguration: NotRequired[CursorConfigurationTypeDef]
    OffsetConfiguration: NotRequired[OffsetConfigurationTypeDef]


class RouteOutputTypeDef(TypedDict):
    Name: str
    Inputs: list[str]
    GroupFiltersList: list[GroupFiltersOutputTypeDef]


FilterExpressionUnionTypeDef = Union[FilterExpressionTypeDef, FilterExpressionOutputTypeDef]
AthenaConnectorSourceUnionTypeDef = Union[
    AthenaConnectorSourceTypeDef, AthenaConnectorSourceOutputTypeDef
]
CatalogDeltaSourceUnionTypeDef = Union[CatalogDeltaSourceTypeDef, CatalogDeltaSourceOutputTypeDef]
CatalogHudiSourceUnionTypeDef = Union[CatalogHudiSourceTypeDef, CatalogHudiSourceOutputTypeDef]
CatalogIcebergSourceUnionTypeDef = Union[
    CatalogIcebergSourceTypeDef, CatalogIcebergSourceOutputTypeDef
]
CatalogSourceUnionTypeDef = Union[CatalogSourceTypeDef, CatalogSourceOutputTypeDef]
ConnectorDataSourceUnionTypeDef = Union[
    ConnectorDataSourceTypeDef, ConnectorDataSourceOutputTypeDef
]
CustomCodeUnionTypeDef = Union[CustomCodeTypeDef, CustomCodeOutputTypeDef]
DirectJDBCSourceUnionTypeDef = Union[DirectJDBCSourceTypeDef, DirectJDBCSourceOutputTypeDef]


class DynamoDBELTConnectorSourceTypeDef(TypedDict):
    Name: str
    ConnectionOptions: NotRequired[DDBELTConnectionOptionsTypeDef]
    OutputSchemas: NotRequired[Sequence[GlueSchemaUnionTypeDef]]


class S3HyperDirectTargetTypeDef(TypedDict):
    Name: str
    Inputs: Sequence[str]
    Path: str
    Format: NotRequired[TargetFormatType]
    PartitionKeys: NotRequired[Sequence[Sequence[str]]]
    Compression: NotRequired[Literal["uncompressed"]]
    SchemaChangePolicy: NotRequired[DirectSchemaChangePolicyTypeDef]
    AutoDataQuality: NotRequired[AutoDataQualityTypeDef]
    OutputSchemas: NotRequired[Sequence[GlueSchemaUnionTypeDef]]


JDBCConnectorTargetUnionTypeDef = Union[
    JDBCConnectorTargetTypeDef, JDBCConnectorTargetOutputTypeDef
]
S3CatalogDeltaSourceUnionTypeDef = Union[
    S3CatalogDeltaSourceTypeDef, S3CatalogDeltaSourceOutputTypeDef
]
S3CatalogHudiSourceUnionTypeDef = Union[
    S3CatalogHudiSourceTypeDef, S3CatalogHudiSourceOutputTypeDef
]
S3CatalogIcebergSourceUnionTypeDef = Union[
    S3CatalogIcebergSourceTypeDef, S3CatalogIcebergSourceOutputTypeDef
]
S3CsvSourceUnionTypeDef = Union[S3CsvSourceTypeDef, S3CsvSourceOutputTypeDef]
S3DeltaCatalogTargetUnionTypeDef = Union[
    S3DeltaCatalogTargetTypeDef, S3DeltaCatalogTargetOutputTypeDef
]
S3DeltaSourceUnionTypeDef = Union[S3DeltaSourceTypeDef, S3DeltaSourceOutputTypeDef]
S3DirectTargetUnionTypeDef = Union[S3DirectTargetTypeDef, S3DirectTargetOutputTypeDef]
S3ExcelSourceUnionTypeDef = Union[S3ExcelSourceTypeDef, S3ExcelSourceOutputTypeDef]
S3HudiCatalogTargetUnionTypeDef = Union[
    S3HudiCatalogTargetTypeDef, S3HudiCatalogTargetOutputTypeDef
]
S3HudiSourceUnionTypeDef = Union[S3HudiSourceTypeDef, S3HudiSourceOutputTypeDef]
S3IcebergDirectTargetUnionTypeDef = Union[
    S3IcebergDirectTargetTypeDef, S3IcebergDirectTargetOutputTypeDef
]
S3JsonSourceUnionTypeDef = Union[S3JsonSourceTypeDef, S3JsonSourceOutputTypeDef]
S3ParquetSourceUnionTypeDef = Union[S3ParquetSourceTypeDef, S3ParquetSourceOutputTypeDef]
SparkConnectorSourceUnionTypeDef = Union[
    SparkConnectorSourceTypeDef, SparkConnectorSourceOutputTypeDef
]
SparkConnectorTargetUnionTypeDef = Union[
    SparkConnectorTargetTypeDef, SparkConnectorTargetOutputTypeDef
]
SparkSQLUnionTypeDef = Union[SparkSQLTypeDef, SparkSQLOutputTypeDef]
DataSourceUnionTypeDef = Union[DataSourceTypeDef, DataSourceOutputTypeDef]
CreateTableOptimizerRequestTypeDef = TypedDict(
    "CreateTableOptimizerRequestTypeDef",
    {
        "CatalogId": str,
        "DatabaseName": str,
        "TableName": str,
        "Type": TableOptimizerTypeType,
        "TableOptimizerConfiguration": TableOptimizerConfigurationTypeDef,
    },
)
UpdateTableOptimizerRequestTypeDef = TypedDict(
    "UpdateTableOptimizerRequestTypeDef",
    {
        "CatalogId": str,
        "DatabaseName": str,
        "TableName": str,
        "Type": TableOptimizerTypeType,
        "TableOptimizerConfiguration": TableOptimizerConfigurationTypeDef,
    },
)


class ListTableOptimizerRunsResponseTypeDef(TypedDict):
    CatalogId: str
    DatabaseName: str
    TableName: str
    TableOptimizerRuns: list[TableOptimizerRunTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


TableOptimizerTypeDef = TypedDict(
    "TableOptimizerTypeDef",
    {
        "type": NotRequired[TableOptimizerTypeType],
        "configuration": NotRequired[TableOptimizerConfigurationTypeDef],
        "lastRun": NotRequired[TableOptimizerRunTypeDef],
        "configurationSource": NotRequired[ConfigurationSourceType],
    },
)
IcebergSchemaUnionTypeDef = Union[IcebergSchemaTypeDef, IcebergSchemaOutputTypeDef]


class ListIntegrationTablePropertiesResponseTypeDef(TypedDict):
    IntegrationTablePropertiesList: list[IntegrationTablePropertiesTypeDef]
    Marker: str
    ResponseMetadata: ResponseMetadataTypeDef


class CreateIntegrationTablePropertiesRequestTypeDef(TypedDict):
    ResourceArn: str
    TableName: str
    SourceTableConfig: NotRequired[SourceTableConfigUnionTypeDef]
    TargetTableConfig: NotRequired[TargetTableConfigUnionTypeDef]


class UpdateIntegrationTablePropertiesRequestTypeDef(TypedDict):
    ResourceArn: str
    TableName: str
    SourceTableConfig: NotRequired[SourceTableConfigUnionTypeDef]
    TargetTableConfig: NotRequired[TargetTableConfigUnionTypeDef]


JDBCConnectorSourceUnionTypeDef = Union[
    JDBCConnectorSourceTypeDef, JDBCConnectorSourceOutputTypeDef
]
JoinUnionTypeDef = Union[JoinTypeDef, JoinOutputTypeDef]


class GetMLTaskRunsResponseTypeDef(TypedDict):
    TaskRuns: list[TaskRunTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


ApplyMappingUnionTypeDef = Union[ApplyMappingTypeDef, ApplyMappingOutputTypeDef]


class ConnectionTypeDef(TypedDict):
    Name: NotRequired[str]
    Description: NotRequired[str]
    ConnectionType: NotRequired[ConnectionTypeType]
    MatchCriteria: NotRequired[list[str]]
    ConnectionProperties: NotRequired[dict[ConnectionPropertyKeyType, str]]
    SparkProperties: NotRequired[dict[str, str]]
    AthenaProperties: NotRequired[dict[str, str]]
    PythonProperties: NotRequired[dict[str, str]]
    PhysicalConnectionRequirements: NotRequired[PhysicalConnectionRequirementsOutputTypeDef]
    CreationTime: NotRequired[datetime]
    LastUpdatedTime: NotRequired[datetime]
    LastUpdatedBy: NotRequired[str]
    Status: NotRequired[ConnectionStatusType]
    StatusReason: NotRequired[str]
    LastConnectionValidationTime: NotRequired[datetime]
    AuthenticationConfiguration: NotRequired[AuthenticationConfigurationTypeDef]
    ConnectionSchemaVersion: NotRequired[int]
    CompatibleComputeEnvironments: NotRequired[list[ComputeEnvironmentType]]


class ConnectionInputTypeDef(TypedDict):
    Name: str
    ConnectionType: ConnectionTypeType
    ConnectionProperties: Mapping[ConnectionPropertyKeyType, str]
    Description: NotRequired[str]
    MatchCriteria: NotRequired[Sequence[str]]
    SparkProperties: NotRequired[Mapping[str, str]]
    AthenaProperties: NotRequired[Mapping[str, str]]
    PythonProperties: NotRequired[Mapping[str, str]]
    PhysicalConnectionRequirements: NotRequired[PhysicalConnectionRequirementsUnionTypeDef]
    AuthenticationConfiguration: NotRequired[AuthenticationConfigurationInputTypeDef]
    ValidateCredentials: NotRequired[bool]
    ValidateForComputeEnvironments: NotRequired[Sequence[ComputeEnvironmentType]]


class TestConnectionInputTypeDef(TypedDict):
    ConnectionType: ConnectionTypeType
    ConnectionProperties: Mapping[ConnectionPropertyKeyType, str]
    AuthenticationConfiguration: NotRequired[AuthenticationConfigurationInputTypeDef]


RecipeStepUnionTypeDef = Union[RecipeStepTypeDef, RecipeStepOutputTypeDef]


class SearchAssetsInputPaginateTypeDef(TypedDict):
    SearchText: NotRequired[str]
    Sort: NotRequired[SearchSortTypeDef]
    FilterClause: NotRequired[SearchFilterClausePaginatorTypeDef]
    PaginationConfig: NotRequired[PaginatorConfigTypeDef]


class SearchAssetsInputTypeDef(TypedDict):
    SearchText: NotRequired[str]
    MaxResults: NotRequired[int]
    NextToken: NotRequired[str]
    Sort: NotRequired[SearchSortTypeDef]
    FilterClause: NotRequired[SearchFilterClauseTypeDef]


StorageDescriptorUnionTypeDef = Union[StorageDescriptorTypeDef, StorageDescriptorOutputTypeDef]


class GetStatementResponseTypeDef(TypedDict):
    Statement: StatementTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


class ListStatementsResponseTypeDef(TypedDict):
    Statements: list[StatementTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


DynamicTransformUnionTypeDef = Union[DynamicTransformTypeDef, DynamicTransformOutputTypeDef]
RedshiftTargetUnionTypeDef = Union[RedshiftTargetTypeDef, RedshiftTargetOutputTypeDef]
AmazonRedshiftSourceUnionTypeDef = Union[
    AmazonRedshiftSourceTypeDef, AmazonRedshiftSourceOutputTypeDef
]
AmazonRedshiftTargetUnionTypeDef = Union[
    AmazonRedshiftTargetTypeDef, AmazonRedshiftTargetOutputTypeDef
]
SnowflakeSourceUnionTypeDef = Union[SnowflakeSourceTypeDef, SnowflakeSourceOutputTypeDef]
SnowflakeTargetUnionTypeDef = Union[SnowflakeTargetTypeDef, SnowflakeTargetOutputTypeDef]


class FederatedCatalogTypeDef(TypedDict):
    Identifier: NotRequired[str]
    ConnectionName: NotRequired[str]
    ConnectionType: NotRequired[str]
    SyncConfiguration: NotRequired[SyncConfigurationTypeDef]


class TablePaginatorTypeDef(TypedDict):
    Name: str
    DatabaseName: NotRequired[str]
    Description: NotRequired[str]
    Owner: NotRequired[str]
    CreateTime: NotRequired[datetime]
    UpdateTime: NotRequired[datetime]
    LastAccessTime: NotRequired[datetime]
    LastAnalyzedTime: NotRequired[datetime]
    Retention: NotRequired[int]
    StorageDescriptor: NotRequired[StorageDescriptorOutputTypeDef]
    PartitionKeys: NotRequired[list[ColumnOutputTypeDef]]
    ViewOriginalText: NotRequired[str]
    ViewExpandedText: NotRequired[str]
    TableType: NotRequired[str]
    Parameters: NotRequired[dict[str, str]]
    CreatedBy: NotRequired[str]
    IsRegisteredWithLakeFormation: NotRequired[bool]
    TargetTable: NotRequired[TableIdentifierTypeDef]
    CatalogId: NotRequired[str]
    VersionId: NotRequired[str]
    FederatedTable: NotRequired[FederatedTableTypeDef]
    ViewDefinition: NotRequired[ViewDefinitionTypeDef]
    IsMultiDialectView: NotRequired[bool]
    IsMaterializedView: NotRequired[bool]
    IcebergTableMetadata: NotRequired[IcebergTableMetadataTypeDef]
    Status: NotRequired[TableStatusPaginatorTypeDef]
    RLSProperties: NotRequired[RLSPropertiesTypeDef]


class TableTypeDef(TypedDict):
    Name: str
    DatabaseName: NotRequired[str]
    Description: NotRequired[str]
    Owner: NotRequired[str]
    CreateTime: NotRequired[datetime]
    UpdateTime: NotRequired[datetime]
    LastAccessTime: NotRequired[datetime]
    LastAnalyzedTime: NotRequired[datetime]
    Retention: NotRequired[int]
    StorageDescriptor: NotRequired[StorageDescriptorOutputTypeDef]
    PartitionKeys: NotRequired[list[ColumnOutputTypeDef]]
    ViewOriginalText: NotRequired[str]
    ViewExpandedText: NotRequired[str]
    TableType: NotRequired[str]
    Parameters: NotRequired[dict[str, str]]
    CreatedBy: NotRequired[str]
    IsRegisteredWithLakeFormation: NotRequired[bool]
    TargetTable: NotRequired[TableIdentifierTypeDef]
    CatalogId: NotRequired[str]
    VersionId: NotRequired[str]
    FederatedTable: NotRequired[FederatedTableTypeDef]
    ViewDefinition: NotRequired[ViewDefinitionTypeDef]
    IsMultiDialectView: NotRequired[bool]
    IsMaterializedView: NotRequired[bool]
    IcebergTableMetadata: NotRequired[IcebergTableMetadataTypeDef]
    Status: NotRequired[TableStatusTypeDef]
    RLSProperties: NotRequired[RLSPropertiesTypeDef]


DecimalColumnStatisticsDataUnionTypeDef = Union[
    DecimalColumnStatisticsDataTypeDef, DecimalColumnStatisticsDataOutputTypeDef
]


class GetDataQualityEvaluationConfigResponseTypeDef(TypedDict):
    Name: str
    EvaluationRunMode: DataQualityEvaluationRunModeType
    CreatedOn: datetime
    LastModifiedOn: datetime
    Level: DataQualityEvaluationConfigLevelType
    DataSource: DataQualityEvaluationConfigDataSourceOutputTypeDef
    RulesetName: str
    ManagedRulesetName: DataQualityEvaluationConfigManagedRulesetType
    Triggers: list[DataQualityEvaluationConfigTriggerType]
    ScheduleExpression: str
    StartAt: datetime
    EndAt: datetime
    PauseRuns: bool
    Role: str
    NumberOfWorkers: int
    Timeout: int
    AdditionalRunOptions: DataQualityEvaluationConfigAdditionalRunOptionsTypeDef
    AdditionalDataSources: dict[str, DataSourceOutputTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef


class UpdateDataQualityEvaluationConfigResponseTypeDef(TypedDict):
    Name: str
    EvaluationRunMode: DataQualityEvaluationRunModeType
    CreatedOn: datetime
    LastModifiedOn: datetime
    Level: DataQualityEvaluationConfigLevelType
    DataSource: DataQualityEvaluationConfigDataSourceOutputTypeDef
    RulesetName: str
    ManagedRulesetName: DataQualityEvaluationConfigManagedRulesetType
    Triggers: list[DataQualityEvaluationConfigTriggerType]
    ScheduleExpression: str
    StartAt: datetime
    EndAt: datetime
    PauseRuns: bool
    Role: str
    NumberOfWorkers: int
    Timeout: int
    AdditionalRunOptions: DataQualityEvaluationConfigAdditionalRunOptionsTypeDef
    AdditionalDataSources: dict[str, DataSourceOutputTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef


class DataQualityRulesetEvaluationRunTypeDef(TypedDict):
    RunId: NotRequired[str]
    DataSource: NotRequired[DataSourceOutputTypeDef]
    Role: NotRequired[str]
    NumberOfWorkers: NotRequired[int]
    Timeout: NotRequired[int]
    AdditionalRunOptions: NotRequired[DataQualityEvaluationRunAdditionalRunOptionsTypeDef]
    Status: NotRequired[TaskStatusTypeType]
    ErrorString: NotRequired[str]
    StartedOn: NotRequired[datetime]
    LastModifiedOn: NotRequired[datetime]
    CompletedOn: NotRequired[datetime]
    ExecutionTime: NotRequired[int]
    RulesetNames: NotRequired[list[str]]
    ResultIds: NotRequired[list[str]]
    AdditionalDataSources: NotRequired[dict[str, DataSourceOutputTypeDef]]


class GetDataQualityRulesetEvaluationRunResponseTypeDef(TypedDict):
    RunId: str
    DataSource: DataSourceOutputTypeDef
    Role: str
    NumberOfWorkers: int
    Timeout: int
    AdditionalRunOptions: DataQualityEvaluationRunAdditionalRunOptionsTypeDef
    Status: TaskStatusTypeType
    ErrorString: str
    StartedOn: datetime
    LastModifiedOn: datetime
    CompletedOn: datetime
    ExecutionTime: int
    RulesetNames: list[str]
    ResultIds: list[str]
    AdditionalDataSources: dict[str, DataSourceOutputTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef


CatalogKafkaSourceUnionTypeDef = Union[CatalogKafkaSourceTypeDef, CatalogKafkaSourceOutputTypeDef]
DirectKafkaSourceUnionTypeDef = Union[DirectKafkaSourceTypeDef, DirectKafkaSourceOutputTypeDef]
CatalogKinesisSourceUnionTypeDef = Union[
    CatalogKinesisSourceTypeDef, CatalogKinesisSourceOutputTypeDef
]
DirectKinesisSourceUnionTypeDef = Union[
    DirectKinesisSourceTypeDef, DirectKinesisSourceOutputTypeDef
]


class CreateUserDefinedFunctionRequestTypeDef(TypedDict):
    DatabaseName: str
    FunctionInput: UserDefinedFunctionInputTypeDef
    CatalogId: NotRequired[str]


class UpdateUserDefinedFunctionRequestTypeDef(TypedDict):
    DatabaseName: str
    FunctionName: str
    FunctionInput: UserDefinedFunctionInputTypeDef
    CatalogId: NotRequired[str]


StatisticSummaryUnionTypeDef = Union[StatisticSummaryTypeDef, StatisticSummaryOutputTypeDef]
NodeTypeDef = TypedDict(
    "NodeTypeDef",
    {
        "Type": NotRequired[NodeTypeType],
        "Name": NotRequired[str],
        "UniqueId": NotRequired[str],
        "TriggerDetails": NotRequired[TriggerNodeDetailsTypeDef],
        "JobDetails": NotRequired[JobNodeDetailsTypeDef],
        "CrawlerDetails": NotRequired[CrawlerNodeDetailsTypeDef],
    },
)


class UpdateTriggerRequestTypeDef(TypedDict):
    Name: str
    TriggerUpdate: TriggerUpdateTypeDef


class GetMLTransformsResponseTypeDef(TypedDict):
    Transforms: list[MLTransformTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class ConnectorAuthenticationConfigurationTypeDef(TypedDict):
    AuthenticationTypes: Sequence[AuthenticationTypeType]
    OAuth2Properties: NotRequired[ConnectorOAuth2PropertiesTypeDef]
    BasicAuthenticationProperties: NotRequired[BasicAuthenticationPropertiesTypeDef]
    CustomAuthenticationProperties: NotRequired[CustomAuthenticationPropertiesTypeDef]


class CreateDatabaseRequestTypeDef(TypedDict):
    DatabaseInput: DatabaseInputTypeDef
    CatalogId: NotRequired[str]
    Tags: NotRequired[Mapping[str, str]]


class UpdateDatabaseRequestTypeDef(TypedDict):
    Name: str
    DatabaseInput: DatabaseInputTypeDef
    CatalogId: NotRequired[str]


class BatchGetDataQualityResultResponseTypeDef(TypedDict):
    Results: list[DataQualityResultTypeDef]
    ResultsNotFound: list[str]
    ResponseMetadata: ResponseMetadataTypeDef


class BatchGetDataQualityResultV2ResponseTypeDef(TypedDict):
    Results: list[DataQualityResultV2ItemTypeDef]
    ResultsNotFound: list[str]
    ResponseMetadata: ResponseMetadataTypeDef


DataQualityObservationUnionTypeDef = Union[
    DataQualityObservationTypeDef, DataQualityObservationOutputTypeDef
]


class ColumnStatisticsErrorTypeDef(TypedDict):
    ColumnStatistics: NotRequired[ColumnStatisticsOutputTypeDef]
    Error: NotRequired[ErrorDetailTypeDef]


class GetColumnStatisticsForPartitionResponseTypeDef(TypedDict):
    ColumnStatisticsList: list[ColumnStatisticsOutputTypeDef]
    Errors: list[ColumnErrorTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef


class GetColumnStatisticsForTableResponseTypeDef(TypedDict):
    ColumnStatisticsList: list[ColumnStatisticsOutputTypeDef]
    Errors: list[ColumnErrorTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef


class BatchGetPartitionResponseTypeDef(TypedDict):
    Partitions: list[PartitionTypeDef]
    UnprocessedKeys: list[PartitionValueListOutputTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef


class GetPartitionResponseTypeDef(TypedDict):
    Partition: PartitionTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


class GetPartitionsResponseTypeDef(TypedDict):
    Partitions: list[PartitionTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class GetUnfilteredPartitionMetadataResponseTypeDef(TypedDict):
    Partition: PartitionTypeDef
    AuthorizedColumns: list[str]
    IsRegisteredWithLakeFormation: bool
    ResponseMetadata: ResponseMetadataTypeDef


class UnfilteredPartitionTypeDef(TypedDict):
    Partition: NotRequired[PartitionTypeDef]
    AuthorizedColumns: NotRequired[list[str]]
    IsRegisteredWithLakeFormation: NotRequired[bool]


class SourceConfigurationOutputTypeDef(TypedDict):
    RequestMethod: NotRequired[HTTPMethodType]
    RequestPath: NotRequired[str]
    RequestParameters: NotRequired[list[ConnectorPropertyOutputTypeDef]]
    ResponseConfiguration: NotRequired[ResponseConfigurationTypeDef]
    PaginationConfiguration: NotRequired[PaginationConfigurationTypeDef]
    FilterConfiguration: NotRequired[FilterConfigurationOutputTypeDef]


class SourceConfigurationTypeDef(TypedDict):
    RequestMethod: NotRequired[HTTPMethodType]
    RequestPath: NotRequired[str]
    RequestParameters: NotRequired[Sequence[ConnectorPropertyTypeDef]]
    ResponseConfiguration: NotRequired[ResponseConfigurationTypeDef]
    PaginationConfiguration: NotRequired[PaginationConfigurationTypeDef]
    FilterConfiguration: NotRequired[FilterConfigurationTypeDef]


CodeGenConfigurationNodeOutputTypeDef = TypedDict(
    "CodeGenConfigurationNodeOutputTypeDef",
    {
        "AthenaConnectorSource": NotRequired[AthenaConnectorSourceOutputTypeDef],
        "JDBCConnectorSource": NotRequired[JDBCConnectorSourceOutputTypeDef],
        "SparkConnectorSource": NotRequired[SparkConnectorSourceOutputTypeDef],
        "CatalogSource": NotRequired[CatalogSourceOutputTypeDef],
        "RedshiftSource": NotRequired[RedshiftSourceTypeDef],
        "S3CatalogSource": NotRequired[S3CatalogSourceTypeDef],
        "S3CsvSource": NotRequired[S3CsvSourceOutputTypeDef],
        "S3JsonSource": NotRequired[S3JsonSourceOutputTypeDef],
        "S3ParquetSource": NotRequired[S3ParquetSourceOutputTypeDef],
        "RelationalCatalogSource": NotRequired[RelationalCatalogSourceTypeDef],
        "DynamoDBCatalogSource": NotRequired[DynamoDBCatalogSourceTypeDef],
        "JDBCConnectorTarget": NotRequired[JDBCConnectorTargetOutputTypeDef],
        "SparkConnectorTarget": NotRequired[SparkConnectorTargetOutputTypeDef],
        "CatalogTarget": NotRequired[BasicCatalogTargetOutputTypeDef],
        "RedshiftTarget": NotRequired[RedshiftTargetOutputTypeDef],
        "S3CatalogTarget": NotRequired[S3CatalogTargetOutputTypeDef],
        "S3GlueParquetTarget": NotRequired[S3GlueParquetTargetOutputTypeDef],
        "S3DirectTarget": NotRequired[S3DirectTargetOutputTypeDef],
        "ApplyMapping": NotRequired[ApplyMappingOutputTypeDef],
        "SelectFields": NotRequired[SelectFieldsOutputTypeDef],
        "DropFields": NotRequired[DropFieldsOutputTypeDef],
        "RenameField": NotRequired[RenameFieldOutputTypeDef],
        "Spigot": NotRequired[SpigotOutputTypeDef],
        "Join": NotRequired[JoinOutputTypeDef],
        "SplitFields": NotRequired[SplitFieldsOutputTypeDef],
        "SelectFromCollection": NotRequired[SelectFromCollectionOutputTypeDef],
        "FillMissingValues": NotRequired[FillMissingValuesOutputTypeDef],
        "Filter": NotRequired[FilterOutputTypeDef],
        "CustomCode": NotRequired[CustomCodeOutputTypeDef],
        "SparkSQL": NotRequired[SparkSQLOutputTypeDef],
        "DirectKinesisSource": NotRequired[DirectKinesisSourceOutputTypeDef],
        "DirectKafkaSource": NotRequired[DirectKafkaSourceOutputTypeDef],
        "CatalogKinesisSource": NotRequired[CatalogKinesisSourceOutputTypeDef],
        "CatalogKafkaSource": NotRequired[CatalogKafkaSourceOutputTypeDef],
        "DropNullFields": NotRequired[DropNullFieldsOutputTypeDef],
        "Merge": NotRequired[MergeOutputTypeDef],
        "Union": NotRequired[UnionOutputTypeDef],
        "PIIDetection": NotRequired[PIIDetectionOutputTypeDef],
        "Aggregate": NotRequired[AggregateOutputTypeDef],
        "DropDuplicates": NotRequired[DropDuplicatesOutputTypeDef],
        "GovernedCatalogTarget": NotRequired[GovernedCatalogTargetOutputTypeDef],
        "GovernedCatalogSource": NotRequired[GovernedCatalogSourceTypeDef],
        "MicrosoftSQLServerCatalogSource": NotRequired[MicrosoftSQLServerCatalogSourceTypeDef],
        "MySQLCatalogSource": NotRequired[MySQLCatalogSourceTypeDef],
        "OracleSQLCatalogSource": NotRequired[OracleSQLCatalogSourceTypeDef],
        "PostgreSQLCatalogSource": NotRequired[PostgreSQLCatalogSourceTypeDef],
        "MicrosoftSQLServerCatalogTarget": NotRequired[
            MicrosoftSQLServerCatalogTargetOutputTypeDef
        ],
        "MySQLCatalogTarget": NotRequired[MySQLCatalogTargetOutputTypeDef],
        "OracleSQLCatalogTarget": NotRequired[OracleSQLCatalogTargetOutputTypeDef],
        "PostgreSQLCatalogTarget": NotRequired[PostgreSQLCatalogTargetOutputTypeDef],
        "Route": NotRequired[RouteOutputTypeDef],
        "DynamicTransform": NotRequired[DynamicTransformOutputTypeDef],
        "EvaluateDataQuality": NotRequired[EvaluateDataQualityOutputTypeDef],
        "S3CatalogHudiSource": NotRequired[S3CatalogHudiSourceOutputTypeDef],
        "CatalogHudiSource": NotRequired[CatalogHudiSourceOutputTypeDef],
        "S3HudiSource": NotRequired[S3HudiSourceOutputTypeDef],
        "S3HudiCatalogTarget": NotRequired[S3HudiCatalogTargetOutputTypeDef],
        "S3HudiDirectTarget": NotRequired[S3HudiDirectTargetOutputTypeDef],
        "DirectJDBCSource": NotRequired[DirectJDBCSourceOutputTypeDef],
        "S3CatalogDeltaSource": NotRequired[S3CatalogDeltaSourceOutputTypeDef],
        "CatalogDeltaSource": NotRequired[CatalogDeltaSourceOutputTypeDef],
        "S3DeltaSource": NotRequired[S3DeltaSourceOutputTypeDef],
        "S3DeltaCatalogTarget": NotRequired[S3DeltaCatalogTargetOutputTypeDef],
        "S3DeltaDirectTarget": NotRequired[S3DeltaDirectTargetOutputTypeDef],
        "AmazonRedshiftSource": NotRequired[AmazonRedshiftSourceOutputTypeDef],
        "AmazonRedshiftTarget": NotRequired[AmazonRedshiftTargetOutputTypeDef],
        "EvaluateDataQualityMultiFrame": NotRequired[EvaluateDataQualityMultiFrameOutputTypeDef],
        "Recipe": NotRequired[RecipeOutputTypeDef],
        "SnowflakeSource": NotRequired[SnowflakeSourceOutputTypeDef],
        "SnowflakeTarget": NotRequired[SnowflakeTargetOutputTypeDef],
        "ConnectorDataSource": NotRequired[ConnectorDataSourceOutputTypeDef],
        "ConnectorDataTarget": NotRequired[ConnectorDataTargetOutputTypeDef],
        "S3CatalogIcebergSource": NotRequired[S3CatalogIcebergSourceOutputTypeDef],
        "CatalogIcebergSource": NotRequired[CatalogIcebergSourceOutputTypeDef],
        "S3IcebergCatalogTarget": NotRequired[S3IcebergCatalogTargetOutputTypeDef],
        "S3IcebergDirectTarget": NotRequired[S3IcebergDirectTargetOutputTypeDef],
        "S3ExcelSource": NotRequired[S3ExcelSourceOutputTypeDef],
        "S3HyperDirectTarget": NotRequired[S3HyperDirectTargetOutputTypeDef],
        "DynamoDBELTConnectorSource": NotRequired[DynamoDBELTConnectorSourceOutputTypeDef],
    },
)
CodeGenConfigurationNodePaginatorTypeDef = TypedDict(
    "CodeGenConfigurationNodePaginatorTypeDef",
    {
        "AthenaConnectorSource": NotRequired[AthenaConnectorSourceOutputTypeDef],
        "JDBCConnectorSource": NotRequired[JDBCConnectorSourceOutputTypeDef],
        "SparkConnectorSource": NotRequired[SparkConnectorSourceOutputTypeDef],
        "CatalogSource": NotRequired[CatalogSourceOutputTypeDef],
        "RedshiftSource": NotRequired[RedshiftSourceTypeDef],
        "S3CatalogSource": NotRequired[S3CatalogSourceTypeDef],
        "S3CsvSource": NotRequired[S3CsvSourceOutputTypeDef],
        "S3JsonSource": NotRequired[S3JsonSourceOutputTypeDef],
        "S3ParquetSource": NotRequired[S3ParquetSourceOutputTypeDef],
        "RelationalCatalogSource": NotRequired[RelationalCatalogSourceTypeDef],
        "DynamoDBCatalogSource": NotRequired[DynamoDBCatalogSourceTypeDef],
        "JDBCConnectorTarget": NotRequired[JDBCConnectorTargetOutputTypeDef],
        "SparkConnectorTarget": NotRequired[SparkConnectorTargetOutputTypeDef],
        "CatalogTarget": NotRequired[BasicCatalogTargetOutputTypeDef],
        "RedshiftTarget": NotRequired[RedshiftTargetOutputTypeDef],
        "S3CatalogTarget": NotRequired[S3CatalogTargetOutputTypeDef],
        "S3GlueParquetTarget": NotRequired[S3GlueParquetTargetOutputTypeDef],
        "S3DirectTarget": NotRequired[S3DirectTargetOutputTypeDef],
        "ApplyMapping": NotRequired[ApplyMappingPaginatorTypeDef],
        "SelectFields": NotRequired[SelectFieldsOutputTypeDef],
        "DropFields": NotRequired[DropFieldsOutputTypeDef],
        "RenameField": NotRequired[RenameFieldOutputTypeDef],
        "Spigot": NotRequired[SpigotOutputTypeDef],
        "Join": NotRequired[JoinOutputTypeDef],
        "SplitFields": NotRequired[SplitFieldsOutputTypeDef],
        "SelectFromCollection": NotRequired[SelectFromCollectionOutputTypeDef],
        "FillMissingValues": NotRequired[FillMissingValuesOutputTypeDef],
        "Filter": NotRequired[FilterOutputTypeDef],
        "CustomCode": NotRequired[CustomCodeOutputTypeDef],
        "SparkSQL": NotRequired[SparkSQLOutputTypeDef],
        "DirectKinesisSource": NotRequired[DirectKinesisSourceOutputTypeDef],
        "DirectKafkaSource": NotRequired[DirectKafkaSourceOutputTypeDef],
        "CatalogKinesisSource": NotRequired[CatalogKinesisSourceOutputTypeDef],
        "CatalogKafkaSource": NotRequired[CatalogKafkaSourceOutputTypeDef],
        "DropNullFields": NotRequired[DropNullFieldsOutputTypeDef],
        "Merge": NotRequired[MergeOutputTypeDef],
        "Union": NotRequired[UnionOutputTypeDef],
        "PIIDetection": NotRequired[PIIDetectionOutputTypeDef],
        "Aggregate": NotRequired[AggregateOutputTypeDef],
        "DropDuplicates": NotRequired[DropDuplicatesOutputTypeDef],
        "GovernedCatalogTarget": NotRequired[GovernedCatalogTargetOutputTypeDef],
        "GovernedCatalogSource": NotRequired[GovernedCatalogSourceTypeDef],
        "MicrosoftSQLServerCatalogSource": NotRequired[MicrosoftSQLServerCatalogSourceTypeDef],
        "MySQLCatalogSource": NotRequired[MySQLCatalogSourceTypeDef],
        "OracleSQLCatalogSource": NotRequired[OracleSQLCatalogSourceTypeDef],
        "PostgreSQLCatalogSource": NotRequired[PostgreSQLCatalogSourceTypeDef],
        "MicrosoftSQLServerCatalogTarget": NotRequired[
            MicrosoftSQLServerCatalogTargetOutputTypeDef
        ],
        "MySQLCatalogTarget": NotRequired[MySQLCatalogTargetOutputTypeDef],
        "OracleSQLCatalogTarget": NotRequired[OracleSQLCatalogTargetOutputTypeDef],
        "PostgreSQLCatalogTarget": NotRequired[PostgreSQLCatalogTargetOutputTypeDef],
        "Route": NotRequired[RouteOutputTypeDef],
        "DynamicTransform": NotRequired[DynamicTransformOutputTypeDef],
        "EvaluateDataQuality": NotRequired[EvaluateDataQualityOutputTypeDef],
        "S3CatalogHudiSource": NotRequired[S3CatalogHudiSourceOutputTypeDef],
        "CatalogHudiSource": NotRequired[CatalogHudiSourceOutputTypeDef],
        "S3HudiSource": NotRequired[S3HudiSourceOutputTypeDef],
        "S3HudiCatalogTarget": NotRequired[S3HudiCatalogTargetOutputTypeDef],
        "S3HudiDirectTarget": NotRequired[S3HudiDirectTargetOutputTypeDef],
        "DirectJDBCSource": NotRequired[DirectJDBCSourceOutputTypeDef],
        "S3CatalogDeltaSource": NotRequired[S3CatalogDeltaSourceOutputTypeDef],
        "CatalogDeltaSource": NotRequired[CatalogDeltaSourceOutputTypeDef],
        "S3DeltaSource": NotRequired[S3DeltaSourceOutputTypeDef],
        "S3DeltaCatalogTarget": NotRequired[S3DeltaCatalogTargetOutputTypeDef],
        "S3DeltaDirectTarget": NotRequired[S3DeltaDirectTargetOutputTypeDef],
        "AmazonRedshiftSource": NotRequired[AmazonRedshiftSourceOutputTypeDef],
        "AmazonRedshiftTarget": NotRequired[AmazonRedshiftTargetOutputTypeDef],
        "EvaluateDataQualityMultiFrame": NotRequired[EvaluateDataQualityMultiFrameOutputTypeDef],
        "Recipe": NotRequired[RecipeOutputTypeDef],
        "SnowflakeSource": NotRequired[SnowflakeSourceOutputTypeDef],
        "SnowflakeTarget": NotRequired[SnowflakeTargetOutputTypeDef],
        "ConnectorDataSource": NotRequired[ConnectorDataSourceOutputTypeDef],
        "ConnectorDataTarget": NotRequired[ConnectorDataTargetOutputTypeDef],
        "S3CatalogIcebergSource": NotRequired[S3CatalogIcebergSourceOutputTypeDef],
        "CatalogIcebergSource": NotRequired[CatalogIcebergSourceOutputTypeDef],
        "S3IcebergCatalogTarget": NotRequired[S3IcebergCatalogTargetOutputTypeDef],
        "S3IcebergDirectTarget": NotRequired[S3IcebergDirectTargetOutputTypeDef],
        "S3ExcelSource": NotRequired[S3ExcelSourceOutputTypeDef],
        "S3HyperDirectTarget": NotRequired[S3HyperDirectTargetOutputTypeDef],
        "DynamoDBELTConnectorSource": NotRequired[DynamoDBELTConnectorSourceOutputTypeDef],
    },
)


class FilterTypeDef(TypedDict):
    Name: str
    Inputs: Sequence[str]
    LogicalOperator: FilterLogicalOperatorType
    Filters: Sequence[FilterExpressionUnionTypeDef]


class GroupFiltersTypeDef(TypedDict):
    GroupName: str
    Filters: Sequence[FilterExpressionUnionTypeDef]
    LogicalOperator: FilterLogicalOperatorType


DynamoDBELTConnectorSourceUnionTypeDef = Union[
    DynamoDBELTConnectorSourceTypeDef, DynamoDBELTConnectorSourceOutputTypeDef
]
S3HyperDirectTargetUnionTypeDef = Union[
    S3HyperDirectTargetTypeDef, S3HyperDirectTargetOutputTypeDef
]


class CreateDataQualityEvaluationConfigRequestTypeDef(TypedDict):
    Name: str
    Level: DataQualityEvaluationConfigLevelType
    DataSource: DataQualityEvaluationConfigDataSourceUnionTypeDef
    Role: str
    RulesetName: NotRequired[str]
    ManagedRulesetName: NotRequired[DataQualityEvaluationConfigManagedRulesetType]
    Triggers: NotRequired[Sequence[DataQualityEvaluationConfigTriggerType]]
    ScheduleExpression: NotRequired[str]
    StartAt: NotRequired[TimestampTypeDef]
    EndAt: NotRequired[TimestampTypeDef]
    NumberOfWorkers: NotRequired[int]
    Timeout: NotRequired[int]
    AdditionalRunOptions: NotRequired[DataQualityEvaluationConfigAdditionalRunOptionsTypeDef]
    AdditionalDataSources: NotRequired[Mapping[str, DataSourceUnionTypeDef]]
    Tags: NotRequired[Mapping[str, str]]
    ClientToken: NotRequired[str]


class DataQualityResultFilterCriteriaTypeDef(TypedDict):
    DataSource: NotRequired[DataSourceUnionTypeDef]
    JobName: NotRequired[str]
    JobRunId: NotRequired[str]
    StartedAfter: NotRequired[TimestampTypeDef]
    StartedBefore: NotRequired[TimestampTypeDef]
    EvaluationRunMode: NotRequired[DataQualityEvaluationRunModeType]
    DataQualityEvaluationConfig: NotRequired[str]


class DataQualityResultsV2FilterCriteriaTypeDef(TypedDict):
    DataSource: NotRequired[DataSourceUnionTypeDef]
    PublishedAfter: NotRequired[TimestampTypeDef]
    PublishedBefore: NotRequired[TimestampTypeDef]
    Dimensions: NotRequired[Mapping[str, str]]
    EvaluationContext: NotRequired[str]
    EvaluationRunMode: NotRequired[DataQualityEvaluationRunModeType]
    DataQualityEvaluationConfig: NotRequired[str]


class DataQualityRuleRecommendationRunFilterTypeDef(TypedDict):
    DataSource: DataSourceUnionTypeDef
    StartedBefore: NotRequired[TimestampTypeDef]
    StartedAfter: NotRequired[TimestampTypeDef]


class DataQualityRulesetEvaluationRunFilterTypeDef(TypedDict):
    DataSource: DataSourceUnionTypeDef
    StartedBefore: NotRequired[TimestampTypeDef]
    StartedAfter: NotRequired[TimestampTypeDef]
    RulesetName: NotRequired[str]


class StartDataQualityRuleRecommendationRunRequestTypeDef(TypedDict):
    DataSource: DataSourceUnionTypeDef
    Role: str
    NumberOfWorkers: NotRequired[int]
    Timeout: NotRequired[int]
    CreatedRulesetName: NotRequired[str]
    DataQualitySecurityConfiguration: NotRequired[str]
    ClientToken: NotRequired[str]
    AdditionalRunOptions: NotRequired[DataQualityRuleRecommendationRunAdditionalRunOptionsTypeDef]
    RecommendationMode: NotRequired[RecommendationModeType]


class StartDataQualityRulesetEvaluationRunRequestTypeDef(TypedDict):
    DataSource: DataSourceUnionTypeDef
    Role: str
    RulesetNames: Sequence[str]
    NumberOfWorkers: NotRequired[int]
    Timeout: NotRequired[int]
    ClientToken: NotRequired[str]
    AdditionalRunOptions: NotRequired[DataQualityEvaluationRunAdditionalRunOptionsTypeDef]
    AdditionalDataSources: NotRequired[Mapping[str, DataSourceUnionTypeDef]]


class UpdateDataQualityEvaluationConfigRequestTypeDef(TypedDict):
    Name: str
    DataSource: NotRequired[DataQualityEvaluationConfigDataSourceUnionTypeDef]
    RulesetName: NotRequired[str]
    ManagedRulesetName: NotRequired[DataQualityEvaluationConfigManagedRulesetType]
    Triggers: NotRequired[Sequence[DataQualityEvaluationConfigTriggerType]]
    ScheduleExpression: NotRequired[str]
    StartAt: NotRequired[TimestampTypeDef]
    EndAt: NotRequired[TimestampTypeDef]
    PauseRuns: NotRequired[bool]
    Role: NotRequired[str]
    NumberOfWorkers: NotRequired[int]
    Timeout: NotRequired[int]
    AdditionalRunOptions: NotRequired[DataQualityEvaluationConfigAdditionalRunOptionsTypeDef]
    AdditionalDataSources: NotRequired[Mapping[str, DataSourceUnionTypeDef]]


class BatchTableOptimizerTypeDef(TypedDict):
    catalogId: NotRequired[str]
    databaseName: NotRequired[str]
    tableName: NotRequired[str]
    tableOptimizer: NotRequired[TableOptimizerTypeDef]


class GetTableOptimizerResponseTypeDef(TypedDict):
    CatalogId: str
    DatabaseName: str
    TableName: str
    TableOptimizer: TableOptimizerTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


class CreateIcebergTableInputTypeDef(TypedDict):
    Location: str
    Schema: IcebergSchemaUnionTypeDef
    PartitionSpec: NotRequired[IcebergPartitionSpecUnionTypeDef]
    WriteOrder: NotRequired[IcebergSortOrderUnionTypeDef]
    Properties: NotRequired[Mapping[str, str]]


class IcebergTableUpdateTypeDef(TypedDict):
    Schema: IcebergSchemaUnionTypeDef
    Location: str
    PartitionSpec: NotRequired[IcebergPartitionSpecUnionTypeDef]
    SortOrder: NotRequired[IcebergSortOrderUnionTypeDef]
    Properties: NotRequired[Mapping[str, str]]
    Action: NotRequired[IcebergUpdateActionType]
    EncryptionKey: NotRequired[IcebergEncryptedKeyTypeDef]
    KeyId: NotRequired[str]


class GetConnectionResponseTypeDef(TypedDict):
    Connection: ConnectionTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


class GetConnectionsResponseTypeDef(TypedDict):
    ConnectionList: list[ConnectionTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class CreateConnectionRequestTypeDef(TypedDict):
    ConnectionInput: ConnectionInputTypeDef
    CatalogId: NotRequired[str]
    Tags: NotRequired[Mapping[str, str]]


class UpdateConnectionRequestTypeDef(TypedDict):
    Name: str
    ConnectionInput: ConnectionInputTypeDef
    CatalogId: NotRequired[str]


class TestConnectionRequestTypeDef(TypedDict):
    ConnectionName: NotRequired[str]
    CatalogId: NotRequired[str]
    TestConnectionInput: NotRequired[TestConnectionInputTypeDef]


class RecipeTypeDef(TypedDict):
    Name: str
    Inputs: Sequence[str]
    RecipeReference: NotRequired[RecipeReferenceTypeDef]
    RecipeSteps: NotRequired[Sequence[RecipeStepUnionTypeDef]]


class PartitionInputTypeDef(TypedDict):
    Values: NotRequired[Sequence[str]]
    LastAccessTime: NotRequired[TimestampTypeDef]
    StorageDescriptor: NotRequired[StorageDescriptorUnionTypeDef]
    Parameters: NotRequired[Mapping[str, str]]
    LastAnalyzedTime: NotRequired[TimestampTypeDef]


class TableInputTypeDef(TypedDict):
    Name: str
    Description: NotRequired[str]
    Owner: NotRequired[str]
    LastAccessTime: NotRequired[TimestampTypeDef]
    LastAnalyzedTime: NotRequired[TimestampTypeDef]
    Retention: NotRequired[int]
    StorageDescriptor: NotRequired[StorageDescriptorUnionTypeDef]
    PartitionKeys: NotRequired[Sequence[ColumnUnionTypeDef]]
    ViewOriginalText: NotRequired[str]
    ViewExpandedText: NotRequired[str]
    TableType: NotRequired[str]
    Parameters: NotRequired[Mapping[str, str]]
    TargetTable: NotRequired[TableIdentifierTypeDef]
    FederatedTable: NotRequired[FederatedTableTypeDef]
    ViewDefinition: NotRequired[ViewDefinitionInputTypeDef]


class CatalogInputTypeDef(TypedDict):
    Description: NotRequired[str]
    FederatedCatalog: NotRequired[FederatedCatalogTypeDef]
    Parameters: NotRequired[Mapping[str, str]]
    TargetRedshiftCatalog: NotRequired[TargetRedshiftCatalogTypeDef]
    CatalogProperties: NotRequired[CatalogPropertiesTypeDef]
    CreateTableDefaultPermissions: NotRequired[Sequence[PrincipalPermissionsUnionTypeDef]]
    CreateDatabaseDefaultPermissions: NotRequired[Sequence[PrincipalPermissionsUnionTypeDef]]
    AllowFullTableExternalDataAccess: NotRequired[AllowFullTableExternalDataAccessEnumType]
    OverwriteChildResourcePermissionsWithDefault: NotRequired[
        OverwriteChildResourcePermissionsWithDefaultEnumType
    ]


class CatalogTypeDef(TypedDict):
    Name: str
    CatalogId: NotRequired[str]
    ResourceArn: NotRequired[str]
    Description: NotRequired[str]
    Parameters: NotRequired[dict[str, str]]
    CreateTime: NotRequired[datetime]
    UpdateTime: NotRequired[datetime]
    TargetRedshiftCatalog: NotRequired[TargetRedshiftCatalogTypeDef]
    FederatedCatalog: NotRequired[FederatedCatalogTypeDef]
    CatalogProperties: NotRequired[CatalogPropertiesOutputTypeDef]
    CreateTableDefaultPermissions: NotRequired[list[PrincipalPermissionsOutputTypeDef]]
    CreateDatabaseDefaultPermissions: NotRequired[list[PrincipalPermissionsOutputTypeDef]]
    AllowFullTableExternalDataAccess: NotRequired[AllowFullTableExternalDataAccessEnumType]


class GetTablesResponsePaginatorTypeDef(TypedDict):
    TableList: list[TablePaginatorTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class TableVersionPaginatorTypeDef(TypedDict):
    Table: NotRequired[TablePaginatorTypeDef]
    VersionId: NotRequired[str]


class GetTableResponseTypeDef(TypedDict):
    Table: TableTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


class GetTablesResponseTypeDef(TypedDict):
    TableList: list[TableTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class GetUnfilteredTableMetadataResponseTypeDef(TypedDict):
    Table: TableTypeDef
    AuthorizedColumns: list[str]
    IsRegisteredWithLakeFormation: bool
    CellFilters: list[ColumnRowFilterTypeDef]
    QueryAuthorizationId: str
    IsMultiDialectView: bool
    IsMaterializedView: bool
    ResourceArn: str
    IsProtected: bool
    Permissions: list[PermissionType]
    RowFilter: str
    ResponseMetadata: ResponseMetadataTypeDef


class SearchTablesResponseTypeDef(TypedDict):
    TableList: list[TableTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class TableVersionTypeDef(TypedDict):
    Table: NotRequired[TableTypeDef]
    VersionId: NotRequired[str]


ColumnStatisticsDataTypeDef = TypedDict(
    "ColumnStatisticsDataTypeDef",
    {
        "Type": ColumnStatisticsTypeType,
        "BooleanColumnStatisticsData": NotRequired[BooleanColumnStatisticsDataTypeDef],
        "DateColumnStatisticsData": NotRequired[DateColumnStatisticsDataUnionTypeDef],
        "DecimalColumnStatisticsData": NotRequired[DecimalColumnStatisticsDataUnionTypeDef],
        "DoubleColumnStatisticsData": NotRequired[DoubleColumnStatisticsDataTypeDef],
        "LongColumnStatisticsData": NotRequired[LongColumnStatisticsDataTypeDef],
        "StringColumnStatisticsData": NotRequired[StringColumnStatisticsDataTypeDef],
        "BinaryColumnStatisticsData": NotRequired[BinaryColumnStatisticsDataTypeDef],
    },
)


class BatchGetDataQualityRulesetEvaluationRunResponseTypeDef(TypedDict):
    Runs: list[DataQualityRulesetEvaluationRunTypeDef]
    RunsNotFound: list[str]
    ResponseMetadata: ResponseMetadataTypeDef


class WorkflowGraphTypeDef(TypedDict):
    Nodes: NotRequired[list[NodeTypeDef]]
    Edges: NotRequired[list[EdgeTypeDef]]


class PublishDataQualityResultV2RequestTypeDef(TypedDict):
    Dimensions: Mapping[str, str]
    Score: float
    RuleResults: Sequence[DataQualityRuleResultUnionTypeDef]
    EvaluationContext: str
    Tags: NotRequired[Mapping[str, str]]
    ExecutionStartedOn: NotRequired[TimestampTypeDef]
    ExecutionCompletedOn: NotRequired[TimestampTypeDef]
    AnalyzerResults: NotRequired[Sequence[DataQualityAnalyzerResultUnionTypeDef]]
    Observations: NotRequired[Sequence[DataQualityObservationUnionTypeDef]]
    AggregatedMetrics: NotRequired[DataQualityAggregatedMetricsTypeDef]
    Statistics: NotRequired[Sequence[StatisticSummaryUnionTypeDef]]
    RunConfiguration: NotRequired[DataQualityConfigurationV2TypeDef]
    ClientToken: NotRequired[str]
    Descriptors: NotRequired[Mapping[str, str]]
    RulesetName: NotRequired[str]
    DataQualitySecurityConfiguration: NotRequired[str]
    Telemetry: NotRequired[DataQualityTelemetryTypeDef]


class UpdateColumnStatisticsForPartitionResponseTypeDef(TypedDict):
    Errors: list[ColumnStatisticsErrorTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef


class UpdateColumnStatisticsForTableResponseTypeDef(TypedDict):
    Errors: list[ColumnStatisticsErrorTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef


class GetUnfilteredPartitionsMetadataResponseTypeDef(TypedDict):
    UnfilteredPartitions: list[UnfilteredPartitionTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class EntityConfigurationOutputTypeDef(TypedDict):
    SourceConfiguration: NotRequired[SourceConfigurationOutputTypeDef]
    Schema: NotRequired[dict[str, FieldDefinitionOutputTypeDef]]


class EntityConfigurationTypeDef(TypedDict):
    SourceConfiguration: NotRequired[SourceConfigurationTypeDef]
    Schema: NotRequired[Mapping[str, FieldDefinitionTypeDef]]


class JobTypeDef(TypedDict):
    Name: NotRequired[str]
    JobMode: NotRequired[JobModeType]
    JobRunQueuingEnabled: NotRequired[bool]
    Description: NotRequired[str]
    LogUri: NotRequired[str]
    Role: NotRequired[str]
    CreatedOn: NotRequired[datetime]
    LastModifiedOn: NotRequired[datetime]
    ExecutionProperty: NotRequired[ExecutionPropertyTypeDef]
    Command: NotRequired[JobCommandTypeDef]
    DefaultArguments: NotRequired[dict[str, str]]
    NonOverridableArguments: NotRequired[dict[str, str]]
    Connections: NotRequired[ConnectionsListOutputTypeDef]
    MaxRetries: NotRequired[int]
    AllocatedCapacity: NotRequired[int]
    Timeout: NotRequired[int]
    MaxCapacity: NotRequired[float]
    WorkerType: NotRequired[WorkerTypeType]
    NumberOfWorkers: NotRequired[int]
    SecurityConfiguration: NotRequired[str]
    NotificationProperty: NotRequired[NotificationPropertyTypeDef]
    GlueVersion: NotRequired[str]
    CodeGenConfigurationNodes: NotRequired[dict[str, CodeGenConfigurationNodeOutputTypeDef]]
    ExecutionClass: NotRequired[ExecutionClassType]
    SourceControlDetails: NotRequired[SourceControlDetailsTypeDef]
    MaintenanceWindow: NotRequired[str]
    ProfileName: NotRequired[str]
    AutoUpgradeMetadata: NotRequired[AutoUpgradeMetadataTypeDef]


class JobPaginatorTypeDef(TypedDict):
    Name: NotRequired[str]
    JobMode: NotRequired[JobModeType]
    JobRunQueuingEnabled: NotRequired[bool]
    Description: NotRequired[str]
    LogUri: NotRequired[str]
    Role: NotRequired[str]
    CreatedOn: NotRequired[datetime]
    LastModifiedOn: NotRequired[datetime]
    ExecutionProperty: NotRequired[ExecutionPropertyTypeDef]
    Command: NotRequired[JobCommandTypeDef]
    DefaultArguments: NotRequired[dict[str, str]]
    NonOverridableArguments: NotRequired[dict[str, str]]
    Connections: NotRequired[ConnectionsListOutputTypeDef]
    MaxRetries: NotRequired[int]
    AllocatedCapacity: NotRequired[int]
    Timeout: NotRequired[int]
    MaxCapacity: NotRequired[float]
    WorkerType: NotRequired[WorkerTypeType]
    NumberOfWorkers: NotRequired[int]
    SecurityConfiguration: NotRequired[str]
    NotificationProperty: NotRequired[NotificationPropertyTypeDef]
    GlueVersion: NotRequired[str]
    CodeGenConfigurationNodes: NotRequired[dict[str, CodeGenConfigurationNodePaginatorTypeDef]]
    ExecutionClass: NotRequired[ExecutionClassType]
    SourceControlDetails: NotRequired[SourceControlDetailsTypeDef]
    MaintenanceWindow: NotRequired[str]
    ProfileName: NotRequired[str]
    AutoUpgradeMetadata: NotRequired[AutoUpgradeMetadataTypeDef]


FilterUnionTypeDef = Union[FilterTypeDef, FilterOutputTypeDef]
GroupFiltersUnionTypeDef = Union[GroupFiltersTypeDef, GroupFiltersOutputTypeDef]


class ListDataQualityResultsRequestTypeDef(TypedDict):
    Filter: NotRequired[DataQualityResultFilterCriteriaTypeDef]
    NextToken: NotRequired[str]
    MaxResults: NotRequired[int]


class ListDataQualityResultsV2RequestPaginateTypeDef(TypedDict):
    Filter: NotRequired[DataQualityResultsV2FilterCriteriaTypeDef]
    PaginationConfig: NotRequired[PaginatorConfigTypeDef]


class ListDataQualityResultsV2RequestTypeDef(TypedDict):
    Filter: NotRequired[DataQualityResultsV2FilterCriteriaTypeDef]
    NextToken: NotRequired[str]
    MaxResults: NotRequired[int]


class ListDataQualityRuleRecommendationRunsRequestTypeDef(TypedDict):
    Filter: NotRequired[DataQualityRuleRecommendationRunFilterTypeDef]
    NextToken: NotRequired[str]
    MaxResults: NotRequired[int]
    Tags: NotRequired[Mapping[str, str]]


class ListDataQualityRulesetEvaluationRunsRequestTypeDef(TypedDict):
    Filter: NotRequired[DataQualityRulesetEvaluationRunFilterTypeDef]
    NextToken: NotRequired[str]
    MaxResults: NotRequired[int]


class BatchGetTableOptimizerResponseTypeDef(TypedDict):
    TableOptimizers: list[BatchTableOptimizerTypeDef]
    Failures: list[BatchGetTableOptimizerErrorTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef


class IcebergInputTypeDef(TypedDict):
    MetadataOperation: Literal["CREATE"]
    Version: NotRequired[str]
    CreateIcebergTableInput: NotRequired[CreateIcebergTableInputTypeDef]


class UpdateIcebergTableInputTypeDef(TypedDict):
    Updates: Sequence[IcebergTableUpdateTypeDef]


RecipeUnionTypeDef = Union[RecipeTypeDef, RecipeOutputTypeDef]


class BatchCreatePartitionRequestTypeDef(TypedDict):
    DatabaseName: str
    TableName: str
    PartitionInputList: Sequence[PartitionInputTypeDef]
    CatalogId: NotRequired[str]


class BatchUpdatePartitionRequestEntryTypeDef(TypedDict):
    PartitionValueList: Sequence[str]
    PartitionInput: PartitionInputTypeDef


class CreatePartitionRequestTypeDef(TypedDict):
    DatabaseName: str
    TableName: str
    PartitionInput: PartitionInputTypeDef
    CatalogId: NotRequired[str]


class UpdatePartitionRequestTypeDef(TypedDict):
    DatabaseName: str
    TableName: str
    PartitionValueList: Sequence[str]
    PartitionInput: PartitionInputTypeDef
    CatalogId: NotRequired[str]


class CreateCatalogRequestTypeDef(TypedDict):
    Name: str
    CatalogInput: CatalogInputTypeDef
    Tags: NotRequired[Mapping[str, str]]


class UpdateCatalogRequestTypeDef(TypedDict):
    CatalogId: str
    CatalogInput: CatalogInputTypeDef


class GetCatalogResponseTypeDef(TypedDict):
    Catalog: CatalogTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


class GetCatalogsResponseTypeDef(TypedDict):
    CatalogList: list[CatalogTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class GetTableVersionsResponsePaginatorTypeDef(TypedDict):
    TableVersions: list[TableVersionPaginatorTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class GetTableVersionResponseTypeDef(TypedDict):
    TableVersion: TableVersionTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


class GetTableVersionsResponseTypeDef(TypedDict):
    TableVersions: list[TableVersionTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


ColumnStatisticsDataUnionTypeDef = Union[
    ColumnStatisticsDataTypeDef, ColumnStatisticsDataOutputTypeDef
]


class WorkflowRunTypeDef(TypedDict):
    Name: NotRequired[str]
    WorkflowRunId: NotRequired[str]
    PreviousRunId: NotRequired[str]
    WorkflowRunProperties: NotRequired[dict[str, str]]
    StartedOn: NotRequired[datetime]
    CompletedOn: NotRequired[datetime]
    Status: NotRequired[WorkflowRunStatusType]
    ErrorMessage: NotRequired[str]
    Statistics: NotRequired[WorkflowRunStatisticsTypeDef]
    Graph: NotRequired[WorkflowGraphTypeDef]
    StartingEventBatchCondition: NotRequired[StartingEventBatchConditionTypeDef]


class RestConfigurationOutputTypeDef(TypedDict):
    GlobalSourceConfiguration: NotRequired[SourceConfigurationOutputTypeDef]
    ValidationEndpointConfiguration: NotRequired[SourceConfigurationOutputTypeDef]
    EntityConfigurations: NotRequired[dict[str, EntityConfigurationOutputTypeDef]]


class RestConfigurationTypeDef(TypedDict):
    GlobalSourceConfiguration: NotRequired[SourceConfigurationTypeDef]
    ValidationEndpointConfiguration: NotRequired[SourceConfigurationTypeDef]
    EntityConfigurations: NotRequired[Mapping[str, EntityConfigurationTypeDef]]


class BatchGetJobsResponseTypeDef(TypedDict):
    Jobs: list[JobTypeDef]
    JobsNotFound: list[str]
    ResponseMetadata: ResponseMetadataTypeDef


class GetJobResponseTypeDef(TypedDict):
    Job: JobTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


class GetJobsResponseTypeDef(TypedDict):
    Jobs: list[JobTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class GetJobsResponsePaginatorTypeDef(TypedDict):
    Jobs: list[JobPaginatorTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class RouteTypeDef(TypedDict):
    Name: str
    Inputs: Sequence[str]
    GroupFiltersList: Sequence[GroupFiltersUnionTypeDef]


class OpenTableFormatInputTypeDef(TypedDict):
    IcebergInput: NotRequired[IcebergInputTypeDef]


class UpdateIcebergInputTypeDef(TypedDict):
    UpdateIcebergTableInput: UpdateIcebergTableInputTypeDef


class BatchUpdatePartitionRequestTypeDef(TypedDict):
    DatabaseName: str
    TableName: str
    Entries: Sequence[BatchUpdatePartitionRequestEntryTypeDef]
    CatalogId: NotRequired[str]


class ColumnStatisticsTypeDef(TypedDict):
    ColumnName: str
    ColumnType: str
    AnalyzedTime: TimestampTypeDef
    StatisticsData: ColumnStatisticsDataUnionTypeDef


class GetWorkflowRunResponseTypeDef(TypedDict):
    Run: WorkflowRunTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


class GetWorkflowRunsResponseTypeDef(TypedDict):
    Runs: list[WorkflowRunTypeDef]
    ResponseMetadata: ResponseMetadataTypeDef
    NextToken: NotRequired[str]


class WorkflowTypeDef(TypedDict):
    Name: NotRequired[str]
    Description: NotRequired[str]
    DefaultRunProperties: NotRequired[dict[str, str]]
    CreatedOn: NotRequired[datetime]
    LastModifiedOn: NotRequired[datetime]
    LastRun: NotRequired[WorkflowRunTypeDef]
    Graph: NotRequired[WorkflowGraphTypeDef]
    MaxConcurrentRuns: NotRequired[int]
    BlueprintDetails: NotRequired[BlueprintDetailsTypeDef]


class DescribeConnectionTypeResponseTypeDef(TypedDict):
    ConnectionType: str
    Description: str
    Capabilities: CapabilitiesTypeDef
    ConnectionProperties: dict[str, PropertyTypeDef]
    ConnectionOptions: dict[str, PropertyTypeDef]
    AuthenticationConfiguration: AuthConfigurationTypeDef
    ComputeEnvironmentConfigurations: dict[str, ComputeEnvironmentConfigurationTypeDef]
    PhysicalConnectionRequirements: dict[str, PropertyTypeDef]
    AthenaConnectionProperties: dict[str, PropertyTypeDef]
    PythonConnectionProperties: dict[str, PropertyTypeDef]
    SparkConnectionProperties: dict[str, PropertyTypeDef]
    RestConfiguration: RestConfigurationOutputTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


RestConfigurationUnionTypeDef = Union[RestConfigurationTypeDef, RestConfigurationOutputTypeDef]
RouteUnionTypeDef = Union[RouteTypeDef, RouteOutputTypeDef]


class CreateTableRequestTypeDef(TypedDict):
    DatabaseName: str
    CatalogId: NotRequired[str]
    Name: NotRequired[str]
    TableInput: NotRequired[TableInputTypeDef]
    PartitionIndexes: NotRequired[Sequence[PartitionIndexTypeDef]]
    TransactionId: NotRequired[str]
    OpenTableFormatInput: NotRequired[OpenTableFormatInputTypeDef]


class UpdateOpenTableFormatInputTypeDef(TypedDict):
    UpdateIcebergInput: NotRequired[UpdateIcebergInputTypeDef]


ColumnStatisticsUnionTypeDef = Union[ColumnStatisticsTypeDef, ColumnStatisticsOutputTypeDef]


class BatchGetWorkflowsResponseTypeDef(TypedDict):
    Workflows: list[WorkflowTypeDef]
    MissingWorkflows: list[str]
    ResponseMetadata: ResponseMetadataTypeDef


class GetWorkflowResponseTypeDef(TypedDict):
    Workflow: WorkflowTypeDef
    ResponseMetadata: ResponseMetadataTypeDef


class RegisterConnectionTypeRequestTypeDef(TypedDict):
    ConnectionType: str
    IntegrationType: Literal["REST"]
    ConnectionProperties: ConnectionPropertiesConfigurationTypeDef
    ConnectorAuthenticationConfiguration: ConnectorAuthenticationConfigurationTypeDef
    RestConfiguration: RestConfigurationUnionTypeDef
    Description: NotRequired[str]
    Tags: NotRequired[Mapping[str, str]]


CodeGenConfigurationNodeTypeDef = TypedDict(
    "CodeGenConfigurationNodeTypeDef",
    {
        "AthenaConnectorSource": NotRequired[AthenaConnectorSourceUnionTypeDef],
        "JDBCConnectorSource": NotRequired[JDBCConnectorSourceUnionTypeDef],
        "SparkConnectorSource": NotRequired[SparkConnectorSourceUnionTypeDef],
        "CatalogSource": NotRequired[CatalogSourceUnionTypeDef],
        "RedshiftSource": NotRequired[RedshiftSourceTypeDef],
        "S3CatalogSource": NotRequired[S3CatalogSourceTypeDef],
        "S3CsvSource": NotRequired[S3CsvSourceUnionTypeDef],
        "S3JsonSource": NotRequired[S3JsonSourceUnionTypeDef],
        "S3ParquetSource": NotRequired[S3ParquetSourceUnionTypeDef],
        "RelationalCatalogSource": NotRequired[RelationalCatalogSourceTypeDef],
        "DynamoDBCatalogSource": NotRequired[DynamoDBCatalogSourceTypeDef],
        "JDBCConnectorTarget": NotRequired[JDBCConnectorTargetUnionTypeDef],
        "SparkConnectorTarget": NotRequired[SparkConnectorTargetUnionTypeDef],
        "CatalogTarget": NotRequired[BasicCatalogTargetUnionTypeDef],
        "RedshiftTarget": NotRequired[RedshiftTargetUnionTypeDef],
        "S3CatalogTarget": NotRequired[S3CatalogTargetUnionTypeDef],
        "S3GlueParquetTarget": NotRequired[S3GlueParquetTargetUnionTypeDef],
        "S3DirectTarget": NotRequired[S3DirectTargetUnionTypeDef],
        "ApplyMapping": NotRequired[ApplyMappingUnionTypeDef],
        "SelectFields": NotRequired[SelectFieldsUnionTypeDef],
        "DropFields": NotRequired[DropFieldsUnionTypeDef],
        "RenameField": NotRequired[RenameFieldUnionTypeDef],
        "Spigot": NotRequired[SpigotUnionTypeDef],
        "Join": NotRequired[JoinUnionTypeDef],
        "SplitFields": NotRequired[SplitFieldsUnionTypeDef],
        "SelectFromCollection": NotRequired[SelectFromCollectionUnionTypeDef],
        "FillMissingValues": NotRequired[FillMissingValuesUnionTypeDef],
        "Filter": NotRequired[FilterUnionTypeDef],
        "CustomCode": NotRequired[CustomCodeUnionTypeDef],
        "SparkSQL": NotRequired[SparkSQLUnionTypeDef],
        "DirectKinesisSource": NotRequired[DirectKinesisSourceUnionTypeDef],
        "DirectKafkaSource": NotRequired[DirectKafkaSourceUnionTypeDef],
        "CatalogKinesisSource": NotRequired[CatalogKinesisSourceUnionTypeDef],
        "CatalogKafkaSource": NotRequired[CatalogKafkaSourceUnionTypeDef],
        "DropNullFields": NotRequired[DropNullFieldsUnionTypeDef],
        "Merge": NotRequired[MergeUnionTypeDef],
        "Union": NotRequired[UnionUnionTypeDef],
        "PIIDetection": NotRequired[PIIDetectionUnionTypeDef],
        "Aggregate": NotRequired[AggregateUnionTypeDef],
        "DropDuplicates": NotRequired[DropDuplicatesUnionTypeDef],
        "GovernedCatalogTarget": NotRequired[GovernedCatalogTargetUnionTypeDef],
        "GovernedCatalogSource": NotRequired[GovernedCatalogSourceTypeDef],
        "MicrosoftSQLServerCatalogSource": NotRequired[MicrosoftSQLServerCatalogSourceTypeDef],
        "MySQLCatalogSource": NotRequired[MySQLCatalogSourceTypeDef],
        "OracleSQLCatalogSource": NotRequired[OracleSQLCatalogSourceTypeDef],
        "PostgreSQLCatalogSource": NotRequired[PostgreSQLCatalogSourceTypeDef],
        "MicrosoftSQLServerCatalogTarget": NotRequired[MicrosoftSQLServerCatalogTargetUnionTypeDef],
        "MySQLCatalogTarget": NotRequired[MySQLCatalogTargetUnionTypeDef],
        "OracleSQLCatalogTarget": NotRequired[OracleSQLCatalogTargetUnionTypeDef],
        "PostgreSQLCatalogTarget": NotRequired[PostgreSQLCatalogTargetUnionTypeDef],
        "Route": NotRequired[RouteUnionTypeDef],
        "DynamicTransform": NotRequired[DynamicTransformUnionTypeDef],
        "EvaluateDataQuality": NotRequired[EvaluateDataQualityUnionTypeDef],
        "S3CatalogHudiSource": NotRequired[S3CatalogHudiSourceUnionTypeDef],
        "CatalogHudiSource": NotRequired[CatalogHudiSourceUnionTypeDef],
        "S3HudiSource": NotRequired[S3HudiSourceUnionTypeDef],
        "S3HudiCatalogTarget": NotRequired[S3HudiCatalogTargetUnionTypeDef],
        "S3HudiDirectTarget": NotRequired[S3HudiDirectTargetUnionTypeDef],
        "DirectJDBCSource": NotRequired[DirectJDBCSourceUnionTypeDef],
        "S3CatalogDeltaSource": NotRequired[S3CatalogDeltaSourceUnionTypeDef],
        "CatalogDeltaSource": NotRequired[CatalogDeltaSourceUnionTypeDef],
        "S3DeltaSource": NotRequired[S3DeltaSourceUnionTypeDef],
        "S3DeltaCatalogTarget": NotRequired[S3DeltaCatalogTargetUnionTypeDef],
        "S3DeltaDirectTarget": NotRequired[S3DeltaDirectTargetUnionTypeDef],
        "AmazonRedshiftSource": NotRequired[AmazonRedshiftSourceUnionTypeDef],
        "AmazonRedshiftTarget": NotRequired[AmazonRedshiftTargetUnionTypeDef],
        "EvaluateDataQualityMultiFrame": NotRequired[EvaluateDataQualityMultiFrameUnionTypeDef],
        "Recipe": NotRequired[RecipeUnionTypeDef],
        "SnowflakeSource": NotRequired[SnowflakeSourceUnionTypeDef],
        "SnowflakeTarget": NotRequired[SnowflakeTargetUnionTypeDef],
        "ConnectorDataSource": NotRequired[ConnectorDataSourceUnionTypeDef],
        "ConnectorDataTarget": NotRequired[ConnectorDataTargetUnionTypeDef],
        "S3CatalogIcebergSource": NotRequired[S3CatalogIcebergSourceUnionTypeDef],
        "CatalogIcebergSource": NotRequired[CatalogIcebergSourceUnionTypeDef],
        "S3IcebergCatalogTarget": NotRequired[S3IcebergCatalogTargetUnionTypeDef],
        "S3IcebergDirectTarget": NotRequired[S3IcebergDirectTargetUnionTypeDef],
        "S3ExcelSource": NotRequired[S3ExcelSourceUnionTypeDef],
        "S3HyperDirectTarget": NotRequired[S3HyperDirectTargetUnionTypeDef],
        "DynamoDBELTConnectorSource": NotRequired[DynamoDBELTConnectorSourceUnionTypeDef],
    },
)


class UpdateTableRequestTypeDef(TypedDict):
    DatabaseName: str
    CatalogId: NotRequired[str]
    Name: NotRequired[str]
    TableInput: NotRequired[TableInputTypeDef]
    SkipArchive: NotRequired[bool]
    TransactionId: NotRequired[str]
    VersionId: NotRequired[str]
    ViewUpdateAction: NotRequired[ViewUpdateActionType]
    Force: NotRequired[bool]
    UpdateOpenTableFormatInput: NotRequired[UpdateOpenTableFormatInputTypeDef]


class UpdateColumnStatisticsForPartitionRequestTypeDef(TypedDict):
    DatabaseName: str
    TableName: str
    PartitionValues: Sequence[str]
    ColumnStatisticsList: Sequence[ColumnStatisticsUnionTypeDef]
    CatalogId: NotRequired[str]


class UpdateColumnStatisticsForTableRequestTypeDef(TypedDict):
    DatabaseName: str
    TableName: str
    ColumnStatisticsList: Sequence[ColumnStatisticsUnionTypeDef]
    CatalogId: NotRequired[str]


CodeGenConfigurationNodeUnionTypeDef = Union[
    CodeGenConfigurationNodeTypeDef, CodeGenConfigurationNodeOutputTypeDef
]


class CreateJobRequestTypeDef(TypedDict):
    Name: str
    Role: str
    Command: JobCommandTypeDef
    JobMode: NotRequired[JobModeType]
    JobRunQueuingEnabled: NotRequired[bool]
    Description: NotRequired[str]
    LogUri: NotRequired[str]
    ExecutionProperty: NotRequired[ExecutionPropertyTypeDef]
    DefaultArguments: NotRequired[Mapping[str, str]]
    NonOverridableArguments: NotRequired[Mapping[str, str]]
    Connections: NotRequired[ConnectionsListUnionTypeDef]
    MaxRetries: NotRequired[int]
    AllocatedCapacity: NotRequired[int]
    Timeout: NotRequired[int]
    MaxCapacity: NotRequired[float]
    SecurityConfiguration: NotRequired[str]
    Tags: NotRequired[Mapping[str, str]]
    NotificationProperty: NotRequired[NotificationPropertyTypeDef]
    GlueVersion: NotRequired[str]
    NumberOfWorkers: NotRequired[int]
    WorkerType: NotRequired[WorkerTypeType]
    CodeGenConfigurationNodes: NotRequired[Mapping[str, CodeGenConfigurationNodeUnionTypeDef]]
    ExecutionClass: NotRequired[ExecutionClassType]
    SourceControlDetails: NotRequired[SourceControlDetailsTypeDef]
    MaintenanceWindow: NotRequired[str]


class JobUpdateTypeDef(TypedDict):
    JobMode: NotRequired[JobModeType]
    JobRunQueuingEnabled: NotRequired[bool]
    Description: NotRequired[str]
    LogUri: NotRequired[str]
    Role: NotRequired[str]
    ExecutionProperty: NotRequired[ExecutionPropertyTypeDef]
    Command: NotRequired[JobCommandTypeDef]
    DefaultArguments: NotRequired[Mapping[str, str]]
    NonOverridableArguments: NotRequired[Mapping[str, str]]
    Connections: NotRequired[ConnectionsListUnionTypeDef]
    MaxRetries: NotRequired[int]
    AllocatedCapacity: NotRequired[int]
    Timeout: NotRequired[int]
    MaxCapacity: NotRequired[float]
    WorkerType: NotRequired[WorkerTypeType]
    NumberOfWorkers: NotRequired[int]
    SecurityConfiguration: NotRequired[str]
    NotificationProperty: NotRequired[NotificationPropertyTypeDef]
    GlueVersion: NotRequired[str]
    CodeGenConfigurationNodes: NotRequired[Mapping[str, CodeGenConfigurationNodeUnionTypeDef]]
    ExecutionClass: NotRequired[ExecutionClassType]
    SourceControlDetails: NotRequired[SourceControlDetailsTypeDef]
    MaintenanceWindow: NotRequired[str]


class UpdateJobRequestTypeDef(TypedDict):
    JobName: str
    JobUpdate: JobUpdateTypeDef
