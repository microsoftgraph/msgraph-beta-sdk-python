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
    from ...models.security.hunting_saved_function import HuntingSavedFunction
    from ...models.security.hunting_saved_function_collection_response import HuntingSavedFunctionCollectionResponse
    from .count.count_request_builder import CountRequestBuilder
    from .item.hunting_saved_function_item_request_builder import HuntingSavedFunctionItemRequestBuilder

class HuntingSavedFunctionsRequestBuilder(BaseRequestBuilder):
    """
    Provides operations to manage the huntingSavedFunctions property of the microsoft.graph.security entity.
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new HuntingSavedFunctionsRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/security/huntingSavedFunctions{?%24count,%24expand,%24filter,%24orderby,%24search,%24select,%24skip,%24top}", path_parameters)
    
    def by_hunting_saved_function_id(self,hunting_saved_function_id: str) -> HuntingSavedFunctionItemRequestBuilder:
        """
        Provides operations to manage the huntingSavedFunctions property of the microsoft.graph.security entity.
        param hunting_saved_function_id: The unique identifier of huntingSavedFunction
        Returns: HuntingSavedFunctionItemRequestBuilder
        """
        if hunting_saved_function_id is None:
            raise TypeError("hunting_saved_function_id cannot be null.")
        from .item.hunting_saved_function_item_request_builder import HuntingSavedFunctionItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["huntingSavedFunction%2Did"] = hunting_saved_function_id
        return HuntingSavedFunctionItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[HuntingSavedFunctionsRequestBuilderGetQueryParameters]] = None) -> Optional[HuntingSavedFunctionCollectionResponse]:
        """
        Get the huntingSavedFunction objects accessible to the caller. The collection contains saved-function metadata without body. To retrieve a function's Kusto Query Language (KQL) body before editing, get the function by ID. Delegated calls respect the signed-in user's existing Defender hunting access. Application-only callers can retrieve only shared organizational functions.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[HuntingSavedFunctionCollectionResponse]
        Find more info here: https://learn.microsoft.com/graph/api/security-list-huntingsavedfunctions?view=graph-rest-beta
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
        from ...models.security.hunting_saved_function_collection_response import HuntingSavedFunctionCollectionResponse

        return await self.request_adapter.send_async(request_info, HuntingSavedFunctionCollectionResponse, error_mapping)
    
    async def post(self,body: HuntingSavedFunction, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[HuntingSavedFunction]:
        """
        Create a huntingSavedFunction with a caller-provided, immutable ID. Delegated calls respect the signed-in user's existing Defender hunting access. Application-only callers can create only shared organizational functions and must set isShared to true.
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[HuntingSavedFunction]
        Find more info here: https://learn.microsoft.com/graph/api/security-post-huntingsavedfunctions?view=graph-rest-beta
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_post_request_information(
            body, request_configuration
        )
        from ...models.o_data_errors.o_data_error import ODataError

        error_mapping: dict[str, type[ParsableFactory]] = {
            "XXX": ODataError,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ...models.security.hunting_saved_function import HuntingSavedFunction

        return await self.request_adapter.send_async(request_info, HuntingSavedFunction, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[HuntingSavedFunctionsRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        Get the huntingSavedFunction objects accessible to the caller. The collection contains saved-function metadata without body. To retrieve a function's Kusto Query Language (KQL) body before editing, get the function by ID. Delegated calls respect the signed-in user's existing Defender hunting access. Application-only callers can retrieve only shared organizational functions.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def to_post_request_information(self,body: HuntingSavedFunction, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Create a huntingSavedFunction with a caller-provided, immutable ID. Delegated calls respect the signed-in user's existing Defender hunting access. Application-only callers can create only shared organizational functions and must set isShared to true.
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
    
    def with_url(self,raw_url: str) -> HuntingSavedFunctionsRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: HuntingSavedFunctionsRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return HuntingSavedFunctionsRequestBuilder(self.request_adapter, raw_url)
    
    @property
    def count(self) -> CountRequestBuilder:
        """
        Provides operations to count the resources in the collection.
        """
        from .count.count_request_builder import CountRequestBuilder

        return CountRequestBuilder(self.request_adapter, self.path_parameters)
    
    @dataclass
    class HuntingSavedFunctionsRequestBuilderGetQueryParameters():
        """
        Get the huntingSavedFunction objects accessible to the caller. The collection contains saved-function metadata without body. To retrieve a function's Kusto Query Language (KQL) body before editing, get the function by ID. Delegated calls respect the signed-in user's existing Defender hunting access. Application-only callers can retrieve only shared organizational functions.
        """
        def get_query_parameter(self,original_name: str) -> str:
            """
            Maps the query parameters names to their encoded names for the URI template parsing.
            param original_name: The original query parameter name in the class.
            Returns: str
            """
            if original_name is None:
                raise TypeError("original_name cannot be null.")
            if original_name == "count":
                return "%24count"
            if original_name == "expand":
                return "%24expand"
            if original_name == "filter":
                return "%24filter"
            if original_name == "orderby":
                return "%24orderby"
            if original_name == "search":
                return "%24search"
            if original_name == "select":
                return "%24select"
            if original_name == "skip":
                return "%24skip"
            if original_name == "top":
                return "%24top"
            return original_name
        
        # Include count of items
        count: Optional[bool] = None

        # Expand related entities
        expand: Optional[list[str]] = None

        # Filter items by property values
        filter: Optional[str] = None

        # Order items by property values
        orderby: Optional[list[str]] = None

        # Search items by search phrases
        search: Optional[str] = None

        # Select properties to be returned
        select: Optional[list[str]] = None

        # Skip the first n items
        skip: Optional[int] = None

        # Show only the first n items
        top: Optional[int] = None

    
    @dataclass
    class HuntingSavedFunctionsRequestBuilderGetRequestConfiguration(RequestConfiguration[HuntingSavedFunctionsRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    
    @dataclass
    class HuntingSavedFunctionsRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

