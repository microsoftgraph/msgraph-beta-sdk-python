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
    from .........models.cloud_pc_user_profile_bulk_action_result import CloudPcUserProfileBulkActionResult
    from .........models.o_data_errors.o_data_error import ODataError
    from .bulk_export_user_profile_snapshot_post_request_body import BulkExportUserProfileSnapshotPostRequestBody

class BulkExportUserProfileSnapshotRequestBuilder(BaseRequestBuilder):
    """
    Provides operations to call the bulkExportUserProfileSnapshot method.
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new BulkExportUserProfileSnapshotRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/deviceManagement/virtualEndpoint/provisioningPolicies/{cloudPcProvisioningPolicy%2Did}/assignments/{cloudPcProvisioningPolicyAssignment%2Did}/userSettingsPersistenceDetail/bulkExportUserProfileSnapshot", path_parameters)
    
    async def post(self,body: BulkExportUserProfileSnapshotPostRequestBody, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[CloudPcUserProfileBulkActionResult]:
        """
        Export selected snapshots to a customer-managed Azure storage account as a long-running operation. This action is bound to the cloudPCUserSettingsPersistenceDetail entity. Use Get subscriptions and Get storage accounts to discover available storage accounts before you export the snapshots.
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[CloudPcUserProfileBulkActionResult]
        Find more info here: https://learn.microsoft.com/graph/api/cloudpcusersettingspersistencedetail-bulkexportuserprofilesnapshot?view=graph-rest-beta
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_post_request_information(
            body, request_configuration
        )
        from .........models.o_data_errors.o_data_error import ODataError

        error_mapping: dict[str, type[ParsableFactory]] = {
            "XXX": ODataError,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .........models.cloud_pc_user_profile_bulk_action_result import CloudPcUserProfileBulkActionResult

        return await self.request_adapter.send_async(request_info, CloudPcUserProfileBulkActionResult, error_mapping)
    
    def to_post_request_information(self,body: BulkExportUserProfileSnapshotPostRequestBody, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Export selected snapshots to a customer-managed Azure storage account as a long-running operation. This action is bound to the cloudPCUserSettingsPersistenceDetail entity. Use Get subscriptions and Get storage accounts to discover available storage accounts before you export the snapshots.
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = RequestInformation(Method.POST, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        request_info.set_content_from_parsable(self.request_adapter, "application/json", body)
        return request_info
    
    def with_url(self,raw_url: str) -> BulkExportUserProfileSnapshotRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: BulkExportUserProfileSnapshotRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return BulkExportUserProfileSnapshotRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class BulkExportUserProfileSnapshotRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

