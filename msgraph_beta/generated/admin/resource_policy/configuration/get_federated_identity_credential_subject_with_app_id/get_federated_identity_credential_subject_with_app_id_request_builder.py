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
    from .....models.o_data_errors.o_data_error import ODataError
    from .get_federated_identity_credential_subject_with_app_id_get_response import GetFederatedIdentityCredentialSubjectWithAppIdGetResponse

class GetFederatedIdentityCredentialSubjectWithAppIdRequestBuilder(BaseRequestBuilder):
    """
    Provides operations to call the getFederatedIdentityCredentialSubject method.
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]], app_id: Optional[str] = None) -> None:
        """
        Instantiates a new GetFederatedIdentityCredentialSubjectWithAppIdRequestBuilder and sets the default values.
        param app_id: Usage: appId='{appId}'
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        if isinstance(path_parameters, dict):
            path_parameters['appId'] = app_id
        super().__init__(request_adapter, "{+baseurl}/admin/resourcePolicy/configuration/getFederatedIdentityCredentialSubject(appId='{appId}')", path_parameters)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[GetFederatedIdentityCredentialSubjectWithAppIdGetResponse]:
        """
        Compute the federated identity credential subject for a candidate application. This function is side-effect-free. It doesn't set the configured application ID, activate privileged reads, or persist or enumerate applications. Configure the application's federated identity credential with the returned subject, then update privilegedReadSetting.appId separately to activate it.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[GetFederatedIdentityCredentialSubjectWithAppIdGetResponse]
        Find more info here: https://learn.microsoft.com/graph/api/resourcepolicyconfiguration-getfederatedidentitycredentialsubject?view=graph-rest-beta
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
        from .get_federated_identity_credential_subject_with_app_id_get_response import GetFederatedIdentityCredentialSubjectWithAppIdGetResponse

        return await self.request_adapter.send_async(request_info, GetFederatedIdentityCredentialSubjectWithAppIdGetResponse, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Compute the federated identity credential subject for a candidate application. This function is side-effect-free. It doesn't set the configured application ID, activate privileged reads, or persist or enumerate applications. Configure the application's federated identity credential with the returned subject, then update privilegedReadSetting.appId separately to activate it.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> GetFederatedIdentityCredentialSubjectWithAppIdRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: GetFederatedIdentityCredentialSubjectWithAppIdRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return GetFederatedIdentityCredentialSubjectWithAppIdRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class GetFederatedIdentityCredentialSubjectWithAppIdRequestBuilderGetRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

