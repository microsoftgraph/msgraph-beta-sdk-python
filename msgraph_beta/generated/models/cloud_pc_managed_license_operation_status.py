from enum import Enum

class CloudPcManagedLicenseOperationStatus(str, Enum):
    InProgress = "inProgress",
    Succeeded = "succeeded",
    PartiallySucceeded = "partiallySucceeded",
    Failed = "failed",
    UnknownFutureValue = "unknownFutureValue",

