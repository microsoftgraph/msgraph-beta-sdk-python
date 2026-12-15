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
    from ...models.o_data_errors.o_data_error import ODataError
    from ...models.security.hunting_schema_result import HuntingSchemaResult

class MicrosoftGraphSecurityGetHuntingSchemaRequestBuilder(BaseRequestBuilder):
    """
    Provides operations to call the getHuntingSchema method.
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new MicrosoftGraphSecurityGetHuntingSchemaRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/security/microsoft.graph.security.getHuntingSchema()", path_parameters)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[HuntingSchemaResult]:
        """
        Retrieve the advanced hunting schema accessible to the caller, including tables and functions available for advanced hunting with Microsoft Defender XDR. This API supports delegated access on behalf of a signed-in user and application-only access without a signed-in user. For delegated access, the returned schema reflects the signed-in user's effective permissions. Each user within a tenant may have a different effective schema depending on their role and access level. For application-only access, the application must have the ThreatHunting.Read.All application permission granted for the tenant. The returned schema is evaluated in the tenant's application authorization context, rather than against a signed-in user's roles, and reflects the hunting tables and functions available to that context. Saved function metadata includes tenant-shared saved functions, not a user's private saved functions. This function returns both table and function metadata in a huntingSchemaResult. To retrieve only table metadata as a collection, use getHuntingSchemaTables. Common use cases include:
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[HuntingSchemaResult]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        from ...models.o_data_errors.o_data_error import ODataError

        error_mapping: dict[str, type[ParsableFactory]] = {
            "XXX": ODataError,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ...models.security.hunting_schema_result import HuntingSchemaResult

        return await self.request_adapter.send_async(request_info, HuntingSchemaResult, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Retrieve the advanced hunting schema accessible to the caller, including tables and functions available for advanced hunting with Microsoft Defender XDR. This API supports delegated access on behalf of a signed-in user and application-only access without a signed-in user. For delegated access, the returned schema reflects the signed-in user's effective permissions. Each user within a tenant may have a different effective schema depending on their role and access level. For application-only access, the application must have the ThreatHunting.Read.All application permission granted for the tenant. The returned schema is evaluated in the tenant's application authorization context, rather than against a signed-in user's roles, and reflects the hunting tables and functions available to that context. Saved function metadata includes tenant-shared saved functions, not a user's private saved functions. This function returns both table and function metadata in a huntingSchemaResult. To retrieve only table metadata as a collection, use getHuntingSchemaTables. Common use cases include:
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> MicrosoftGraphSecurityGetHuntingSchemaRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: MicrosoftGraphSecurityGetHuntingSchemaRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return MicrosoftGraphSecurityGetHuntingSchemaRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class MicrosoftGraphSecurityGetHuntingSchemaRequestBuilderGetRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

