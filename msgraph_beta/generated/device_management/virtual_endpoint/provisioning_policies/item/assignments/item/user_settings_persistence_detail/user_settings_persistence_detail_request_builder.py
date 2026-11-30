from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.base_request_configuration import RequestConfiguration
from kiota_abstractions.default_query_parameters import QueryParameters
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.method import Method
from kiota_abstractions.request_adapter import RequestAdapter
from kiota_abstractions.request_information import RequestInformation
from kiota_abstractions.request_option import RequestOption
from kiota_abstractions.serialization import Parsable, ParsableFactory
from typing import Any, Optional, TYPE_CHECKING, Union
from warnings import warn

if TYPE_CHECKING:
    from ........models.cloud_p_c_user_settings_persistence_detail import CloudPCUserSettingsPersistenceDetail
    from ........models.o_data_errors.o_data_error import ODataError
    from .batch_cleanup_user_settings_persistence_profile.batch_cleanup_user_settings_persistence_profile_request_builder import BatchCleanupUserSettingsPersistenceProfileRequestBuilder
    from .bulk_create_user_profile_snapshot.bulk_create_user_profile_snapshot_request_builder import BulkCreateUserProfileSnapshotRequestBuilder
    from .bulk_export_user_profile_snapshot.bulk_export_user_profile_snapshot_request_builder import BulkExportUserProfileSnapshotRequestBuilder
    from .retrieve_user_settings_persistence_profiles_with_configuration_id.retrieve_user_settings_persistence_profiles_with_configuration_id_request_builder import RetrieveUserSettingsPersistenceProfilesWithConfigurationIdRequestBuilder
    from .retrieve_user_settings_persistence_profile_usage_with_configuration_id.retrieve_user_settings_persistence_profile_usage_with_configuration_id_request_builder import RetrieveUserSettingsPersistenceProfileUsageWithConfigurationIdRequestBuilder
    from .user_profile_snapshots.user_profile_snapshots_request_builder import UserProfileSnapshotsRequestBuilder

class UserSettingsPersistenceDetailRequestBuilder(BaseRequestBuilder):
    """
    Provides operations to manage the userSettingsPersistenceDetail property of the microsoft.graph.cloudPcProvisioningPolicyAssignment entity.
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new UserSettingsPersistenceDetailRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/deviceManagement/virtualEndpoint/provisioningPolicies/{cloudPcProvisioningPolicy%2Did}/assignments/{cloudPcProvisioningPolicyAssignment%2Did}/userSettingsPersistenceDetail{?%24expand,%24select}", path_parameters)
    
    async def delete(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> None:
        """
        Delete navigation property userSettingsPersistenceDetail for deviceManagement
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: None
        """
        request_info = self.to_delete_request_information(
            request_configuration
        )
        from ........models.o_data_errors.o_data_error import ODataError

        error_mapping: dict[str, type[ParsableFactory]] = {
            "XXX": ODataError,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        return await self.request_adapter.send_no_response_content_async(request_info, error_mapping)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[UserSettingsPersistenceDetailRequestBuilderGetQueryParameters]] = None) -> Optional[CloudPCUserSettingsPersistenceDetail]:
        """
        Get a specific cloudPCUserSettingsPersistenceDetail under the selected policy assignment.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[CloudPCUserSettingsPersistenceDetail]
        Find more info here: https://learn.microsoft.com/graph/api/cloudpcusersettingspersistencedetail-get?view=graph-rest-beta
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        from ........models.o_data_errors.o_data_error import ODataError

        error_mapping: dict[str, type[ParsableFactory]] = {
            "XXX": ODataError,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ........models.cloud_p_c_user_settings_persistence_detail import CloudPCUserSettingsPersistenceDetail

        return await self.request_adapter.send_async(request_info, CloudPCUserSettingsPersistenceDetail, error_mapping)
    
    async def patch(self,body: CloudPCUserSettingsPersistenceDetail, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[CloudPCUserSettingsPersistenceDetail]:
        """
        Update the specific cloudPCUserSettingsPersistenceDetail object for the selected policy assignment.
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[CloudPCUserSettingsPersistenceDetail]
        Find more info here: https://learn.microsoft.com/graph/api/cloudpcusersettingspersistencedetail-update?view=graph-rest-beta
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_patch_request_information(
            body, request_configuration
        )
        from ........models.o_data_errors.o_data_error import ODataError

        error_mapping: dict[str, type[ParsableFactory]] = {
            "XXX": ODataError,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ........models.cloud_p_c_user_settings_persistence_detail import CloudPCUserSettingsPersistenceDetail

        return await self.request_adapter.send_async(request_info, CloudPCUserSettingsPersistenceDetail, error_mapping)
    
    def retrieve_user_settings_persistence_profile_usage_with_configuration_id(self,configuration_id: str) -> RetrieveUserSettingsPersistenceProfileUsageWithConfigurationIdRequestBuilder:
        """
        Provides operations to call the retrieveUserSettingsPersistenceProfileUsage method.
        param configuration_id: Usage: configurationId='{configurationId}'
        Returns: RetrieveUserSettingsPersistenceProfileUsageWithConfigurationIdRequestBuilder
        """
        if configuration_id is None:
            raise TypeError("configuration_id cannot be null.")
        from .retrieve_user_settings_persistence_profile_usage_with_configuration_id.retrieve_user_settings_persistence_profile_usage_with_configuration_id_request_builder import RetrieveUserSettingsPersistenceProfileUsageWithConfigurationIdRequestBuilder

        return RetrieveUserSettingsPersistenceProfileUsageWithConfigurationIdRequestBuilder(self.request_adapter, self.path_parameters, configuration_id)
    
    def retrieve_user_settings_persistence_profiles_with_configuration_id(self,configuration_id: str) -> RetrieveUserSettingsPersistenceProfilesWithConfigurationIdRequestBuilder:
        """
        Provides operations to call the retrieveUserSettingsPersistenceProfiles method.
        param configuration_id: Usage: configurationId='{configurationId}'
        Returns: RetrieveUserSettingsPersistenceProfilesWithConfigurationIdRequestBuilder
        """
        if configuration_id is None:
            raise TypeError("configuration_id cannot be null.")
        from .retrieve_user_settings_persistence_profiles_with_configuration_id.retrieve_user_settings_persistence_profiles_with_configuration_id_request_builder import RetrieveUserSettingsPersistenceProfilesWithConfigurationIdRequestBuilder

        return RetrieveUserSettingsPersistenceProfilesWithConfigurationIdRequestBuilder(self.request_adapter, self.path_parameters, configuration_id)
    
    def to_delete_request_information(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Delete navigation property userSettingsPersistenceDetail for deviceManagement
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.DELETE, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[UserSettingsPersistenceDetailRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        Get a specific cloudPCUserSettingsPersistenceDetail under the selected policy assignment.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def to_patch_request_information(self,body: CloudPCUserSettingsPersistenceDetail, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Update the specific cloudPCUserSettingsPersistenceDetail object for the selected policy assignment.
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = RequestInformation(Method.PATCH, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        request_info.set_content_from_parsable(self.request_adapter, "application/json", body)
        return request_info
    
    def with_url(self,raw_url: str) -> UserSettingsPersistenceDetailRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: UserSettingsPersistenceDetailRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return UserSettingsPersistenceDetailRequestBuilder(self.request_adapter, raw_url)
    
    @property
    def batch_cleanup_user_settings_persistence_profile(self) -> BatchCleanupUserSettingsPersistenceProfileRequestBuilder:
        """
        Provides operations to call the batchCleanupUserSettingsPersistenceProfile method.
        """
        from .batch_cleanup_user_settings_persistence_profile.batch_cleanup_user_settings_persistence_profile_request_builder import BatchCleanupUserSettingsPersistenceProfileRequestBuilder

        return BatchCleanupUserSettingsPersistenceProfileRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def bulk_create_user_profile_snapshot(self) -> BulkCreateUserProfileSnapshotRequestBuilder:
        """
        Provides operations to call the bulkCreateUserProfileSnapshot method.
        """
        from .bulk_create_user_profile_snapshot.bulk_create_user_profile_snapshot_request_builder import BulkCreateUserProfileSnapshotRequestBuilder

        return BulkCreateUserProfileSnapshotRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def bulk_export_user_profile_snapshot(self) -> BulkExportUserProfileSnapshotRequestBuilder:
        """
        Provides operations to call the bulkExportUserProfileSnapshot method.
        """
        from .bulk_export_user_profile_snapshot.bulk_export_user_profile_snapshot_request_builder import BulkExportUserProfileSnapshotRequestBuilder

        return BulkExportUserProfileSnapshotRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def user_profile_snapshots(self) -> UserProfileSnapshotsRequestBuilder:
        """
        Provides operations to manage the userProfileSnapshots property of the microsoft.graph.cloudPCUserSettingsPersistenceDetail entity.
        """
        from .user_profile_snapshots.user_profile_snapshots_request_builder import UserProfileSnapshotsRequestBuilder

        return UserProfileSnapshotsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @dataclass
    class UserSettingsPersistenceDetailRequestBuilderDeleteRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    
    @dataclass
    class UserSettingsPersistenceDetailRequestBuilderGetQueryParameters():
        """
        Get a specific cloudPCUserSettingsPersistenceDetail under the selected policy assignment.
        """
        def get_query_parameter(self,original_name: str) -> str:
            """
            Maps the query parameters names to their encoded names for the URI template parsing.
            param original_name: The original query parameter name in the class.
            Returns: str
            """
            if original_name is None:
                raise TypeError("original_name cannot be null.")
            if original_name == "expand":
                return "%24expand"
            if original_name == "select":
                return "%24select"
            return original_name
        
        # Expand related entities
        expand: Optional[list[str]] = None

        # Select properties to be returned
        select: Optional[list[str]] = None

    
    @dataclass
    class UserSettingsPersistenceDetailRequestBuilderGetRequestConfiguration(RequestConfiguration[UserSettingsPersistenceDetailRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    
    @dataclass
    class UserSettingsPersistenceDetailRequestBuilderPatchRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

