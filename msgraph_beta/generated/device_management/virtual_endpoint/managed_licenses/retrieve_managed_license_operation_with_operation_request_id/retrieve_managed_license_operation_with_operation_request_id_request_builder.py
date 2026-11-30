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
    from .....models.cloud_pc_managed_license_operation import CloudPcManagedLicenseOperation
    from .....models.o_data_errors.o_data_error import ODataError

class RetrieveManagedLicenseOperationWithOperationRequestIdRequestBuilder(BaseRequestBuilder):
    """
    Provides operations to call the retrieveManagedLicenseOperation method.
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]], operation_request_id: Optional[str] = None) -> None:
        """
        Instantiates a new RetrieveManagedLicenseOperationWithOperationRequestIdRequestBuilder and sets the default values.
        param operation_request_id: Usage: operationRequestId='{operationRequestId}'
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        if isinstance(path_parameters, dict):
            path_parameters['operationRequestId'] = operation_request_id
        super().__init__(request_adapter, "{+baseurl}/deviceManagement/virtualEndpoint/managedLicenses/retrieveManagedLicenseOperation(operationRequestId='{operationRequestId}')", path_parameters)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[CloudPcManagedLicenseOperation]:
        """
        Retrieve the status and per-user results of a previously submitted operation on the cloudPcManagedLicense collection. Use the service-generated operationRequestId returned by the submitManagedLicenseOperation request. This function is bound to the managed-license collection and doesn't require an individual managed-license ID. It has no side effects. Submitted operations don't currently expire and aren't scheduled for deletion.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[CloudPcManagedLicenseOperation]
        Find more info here: https://learn.microsoft.com/graph/api/cloudpcmanagedlicense-retrievemanagedlicenseoperation?view=graph-rest-beta
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        from .....models.o_data_errors.o_data_error import ODataError

        error_mapping: dict[str, type[ParsableFactory]] = {
            "XXX": ODataError,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .....models.cloud_pc_managed_license_operation import CloudPcManagedLicenseOperation

        return await self.request_adapter.send_async(request_info, CloudPcManagedLicenseOperation, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Retrieve the status and per-user results of a previously submitted operation on the cloudPcManagedLicense collection. Use the service-generated operationRequestId returned by the submitManagedLicenseOperation request. This function is bound to the managed-license collection and doesn't require an individual managed-license ID. It has no side effects. Submitted operations don't currently expire and aren't scheduled for deletion.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> RetrieveManagedLicenseOperationWithOperationRequestIdRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: RetrieveManagedLicenseOperationWithOperationRequestIdRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return RetrieveManagedLicenseOperationWithOperationRequestIdRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class RetrieveManagedLicenseOperationWithOperationRequestIdRequestBuilderGetRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

