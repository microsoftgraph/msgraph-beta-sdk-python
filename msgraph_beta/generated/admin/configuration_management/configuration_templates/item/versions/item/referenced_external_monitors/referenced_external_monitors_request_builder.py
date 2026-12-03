from __future__ import annotations
from collections.abc import Callable
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.request_adapter import RequestAdapter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .count.count_request_builder import CountRequestBuilder
    from .item.external_tenant_monitors_tenant_item_request_builder import ExternalTenantMonitorsTenantItemRequestBuilder

class ReferencedExternalMonitorsRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /admin/configurationManagement/configurationTemplates/{configurationTemplate-id}/versions/{configurationTemplateVersion-version}/referencedExternalMonitors
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new ReferencedExternalMonitorsRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/admin/configurationManagement/configurationTemplates/{configurationTemplate%2Did}/versions/{configurationTemplateVersion%2Dversion}/referencedExternalMonitors", path_parameters)
    
    def by_external_tenant_monitors_tenant_id(self,external_tenant_monitors_tenant_id: str) -> ExternalTenantMonitorsTenantItemRequestBuilder:
        """
        Provides operations to manage the referencedExternalMonitors property of the microsoft.graph.configurationTemplateVersion entity.
        param external_tenant_monitors_tenant_id: The unique identifier of externalTenantMonitors
        Returns: ExternalTenantMonitorsTenantItemRequestBuilder
        """
        if external_tenant_monitors_tenant_id is None:
            raise TypeError("external_tenant_monitors_tenant_id cannot be null.")
        from .item.external_tenant_monitors_tenant_item_request_builder import ExternalTenantMonitorsTenantItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["externalTenantMonitors%2DtenantId"] = external_tenant_monitors_tenant_id
        return ExternalTenantMonitorsTenantItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    @property
    def count(self) -> CountRequestBuilder:
        """
        Provides operations to count the resources in the collection.
        """
        from .count.count_request_builder import CountRequestBuilder

        return CountRequestBuilder(self.request_adapter, self.path_parameters)
    

