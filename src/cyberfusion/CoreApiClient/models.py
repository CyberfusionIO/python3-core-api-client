from datetime import datetime, time
from enum import StrEnum, IntEnum
from ipaddress import IPv4Address, IPv6Address
from typing import Dict, List, Optional, Union, Any, Literal
from pydantic import RootModel
from pydantic import UUID4, AnyUrl, EmailStr, Field, confloat, conint, constr, BaseModel
from typing import Iterator


class CoreApiModel:
    pass


class BaseCoreApiModel(CoreApiModel, BaseModel):
    pass


class RootCoreApiModel(CoreApiModel, RootModel):
    pass


class RootModelCollectionMixin:
    """Mixin supporting iterating over and accessing items in a root model, without explicitly accessing root.

    Inspired by https://docs.pydantic.dev/2.0/usage/models/#rootmodel-and-custom-root-types
    """

    root: dict | list | None

    def __iter__(self) -> Iterator:
        if not isinstance(self.root, (list, dict)):
            raise TypeError("Type does not support iter")

        return iter(self.root)

    def __getitem__(self, item: Any) -> Any:
        if not isinstance(self.root, (list, dict)):
            raise TypeError("Type does not support getitem")

        return self.root[item]

    def items(self) -> Any:
        if not isinstance(self.root, (dict)):
            raise TypeError("Type does not support items")

        return self.root.items()


class SpecificationMode(StrEnum):
    SINGLE = "Single"
    OR = "Or"
    AND = "And"


class DeploymentStatusEnum(StrEnum):
    PENDING = "Pending"
    FAILED = "Failed"
    SUCCEEDED = "Succeeded"


class ObjectLogTypeEnum(StrEnum):
    CREATE = "Create"
    UPDATE = "Update"
    DELETE = "Delete"


class CauserTypeEnum(StrEnum):
    API_USER = "API User"


class HTTPMethod(StrEnum):
    CONNECT = "CONNECT"
    DELETE = "DELETE"
    GET = "GET"
    HEAD = "HEAD"
    OPTIONS = "OPTIONS"
    PATCH = "PATCH"
    POST = "POST"
    PUT = "PUT"
    TRACE = "TRACE"


class ApiUserAuthenticationMethodEnum(StrEnum):
    API_KEY = "API Key"
    JWT_TOKEN = "JWT Token"


class ApiUserInfo(BaseCoreApiModel):
    id: int
    username: constr(pattern=r"^[a-z0-9-_]+$", min_length=1, max_length=64)
    is_active: bool
    is_superuser: bool
    clusters: List[int]
    customers: List[int]
    service_accounts: List[int]
    authentication_method: ApiUserAuthenticationMethodEnum


class AllowOverrideDirectiveEnum(StrEnum):
    ALL = "All"
    AUTHCONFIG = "AuthConfig"
    FILEINFO = "FileInfo"
    INDEXES = "Indexes"
    LIMIT = "Limit"
    NONE = "None"


class AllowOverrideOptionDirectiveEnum(StrEnum):
    ALL = "All"
    FOLLOWSYMLINKS = "FollowSymLinks"
    INDEXES = "Indexes"
    MULTIVIEWS = "MultiViews"
    SYMLINKSIFOWNERMATCH = "SymLinksIfOwnerMatch"
    NONE = "None"


class BasicAuthenticationRealmCreateRequest(BaseCoreApiModel):
    directory_path: Optional[str]
    uri_path: Optional[str]
    virtual_host_id: int
    name: constr(pattern=r"^[a-zA-Z0-9-_ ]+$", min_length=1, max_length=64)
    htpasswd_file_id: int


class BasicAuthenticationRealmUpdateRequest(BaseCoreApiModel):
    name: Optional[
        constr(pattern=r"^[a-zA-Z0-9-_ ]+$", min_length=1, max_length=64)
    ] = None
    htpasswd_file_id: Optional[int] = None


class BodyLoginAccessToken(BaseCoreApiModel):
    grant_type: Optional[constr(pattern=r"^password$")] = None
    username: str
    password: str
    scope: Optional[str] = ""
    client_id: Optional[str] = None
    client_secret: Optional[str] = None


class BorgArchiveContentObjectTypeEnum(StrEnum):
    REGULAR_FILE = "regular_file"
    DIRECTORY = "directory"
    SYMBOLIC_LINK = "symbolic_link"


class GranularityEnum(StrEnum):
    HOURLY = "hourly"
    DAILY = "daily"
    WEEKLY = "weekly"
    MONTHLY = "monthly"


class BorgArchiveCreateRequest(BaseCoreApiModel):
    borg_repository_id: int
    name: constr(pattern=r"^[a-zA-Z0-9-_]+$", min_length=1, max_length=64)


class BorgArchiveMetadata(BaseCoreApiModel):
    name: constr(pattern=r"^[a-zA-Z0-9-_]+$", min_length=1, max_length=64)
    borg_archive_id: int
    exists_on_server: bool
    contents_path: str


class BorgRepositoryCreateRequest(BaseCoreApiModel):
    name: constr(pattern=r"^[a-z0-9-_]+$", min_length=1, max_length=64)
    unix_user_id: Optional[int]
    keep_hourly: Optional[int]
    keep_daily: Optional[int]
    keep_weekly: Optional[int]
    keep_monthly: Optional[int]
    keep_yearly: Optional[int]
    database_id: Optional[int]


class BorgRepositoryUpdateRequest(BaseCoreApiModel):
    keep_hourly: Optional[int] = None
    keep_daily: Optional[int] = None
    keep_weekly: Optional[int] = None
    keep_monthly: Optional[int] = None
    keep_yearly: Optional[int] = None


class CmsConfigurationConstant(BaseCoreApiModel):
    value: Union[str, int, float, bool]
    index: Optional[conint(ge=0)] = None
    name: constr(pattern=r"^[a-zA-Z0-9_]+$", min_length=1)


class CmsConfigurationConstantUpdateRequest(BaseCoreApiModel):
    value: Union[str, int, float, bool]
    index: Optional[conint(ge=0)] = None
    raw: bool = False


class CmsInstallNextcloudRequest(BaseCoreApiModel):
    database_name: constr(pattern=r"^[a-zA-Z0-9-_]+$", min_length=1, max_length=63)
    database_user_name: constr(pattern=r"^[a-zA-Z0-9-_]+$", min_length=1, max_length=63)
    database_user_password: constr(pattern=r"^[ -~]+$", min_length=1, max_length=255)
    database_host: str
    admin_username: constr(pattern=r"^[a-zA-Z0-9-_]+$", min_length=1, max_length=60)
    admin_password: constr(pattern=r"^[ -~]+$", min_length=24, max_length=255)


class CmsInstallWordpressRequest(BaseCoreApiModel):
    database_name: constr(pattern=r"^[a-zA-Z0-9-_]+$", min_length=1, max_length=63)
    database_user_name: constr(pattern=r"^[a-zA-Z0-9-_]+$", min_length=1, max_length=63)
    database_user_password: constr(pattern=r"^[ -~]+$", min_length=1, max_length=255)
    database_host: str
    admin_username: constr(pattern=r"^[a-zA-Z0-9-_]+$", min_length=1, max_length=60)
    admin_password: constr(pattern=r"^[ -~]+$", min_length=24, max_length=255)
    site_title: constr(pattern=r"^[a-zA-Z0-9-_ ]+$", min_length=1, max_length=253)
    site_url: AnyUrl
    locale: constr(pattern=r"^[a-zA-Z_]+$", min_length=1, max_length=15)
    version: constr(pattern=r"^[0-9.]+$", min_length=1, max_length=20)
    admin_email_address: Optional[EmailStr] = None


class CmsOneTimeLogin(BaseCoreApiModel):
    url: AnyUrl


class CmsOptionNameEnum(StrEnum):
    BLOG_PUBLIC = "blog_public"


class CmsOptionUpdateRequest(BaseCoreApiModel):
    value: conint(ge=0, le=1)


class CmsPlugin(BaseCoreApiModel):
    name: constr(pattern=r"^[a-zA-Z0-9_]+$", min_length=1)
    current_version: constr(pattern=r"^[a-z0-9.-]+$", min_length=1)
    available_version: Optional[constr(pattern=r"^[a-z0-9.-]+$", min_length=1)]
    is_enabled: bool


class CmsSoftwareNameEnum(StrEnum):
    WORDPRESS = "WordPress"
    NEXTCLOUD = "Nextcloud"


class CmsThemeInstallFromRepositoryRequest(BaseCoreApiModel):
    name: constr(pattern=r"^[a-zA-Z0-9-_]+$", min_length=1, max_length=60)
    version: Optional[constr(pattern=r"^[0-9.]+$", min_length=1, max_length=6)]


class CmsThemeInstallFromUrlRequest(BaseCoreApiModel):
    url: AnyUrl


class CmsConfigureRedisRequest(BaseCoreApiModel):
    memory_limit: conint(ge=8)


class CmsAutoInstallWordpressRequest(BaseCoreApiModel):
    site_title: constr(pattern=r"^[a-zA-Z0-9-_ ]+$", min_length=1, max_length=253)
    locale: constr(pattern=r"^[a-zA-Z_]+$", min_length=1, max_length=15)
    version: constr(pattern=r"^[0-9.]+$", min_length=1, max_length=20)
    admin_email_address: Optional[EmailStr] = None


class CmsWoocommerceHpos(BaseCoreApiModel):
    enabled: bool


class CmsServerWpCron(BaseCoreApiModel):
    cron_id: Optional[int]
    disabled_in_wordpress: bool


class CmsDatabaseIndex(BaseCoreApiModel):
    table_name: constr(min_length=1)
    column_name: constr(min_length=1)


class CmsUserCredentialsUpdateRequest(BaseCoreApiModel):
    password: constr(pattern=r"^[ -~]+$", min_length=24, max_length=255)


class CertificateCreateRequest(BaseCoreApiModel):
    certificate: constr(
        pattern=r"^[a-zA-Z0-9-_\+\/=\n ]+$", min_length=1, max_length=65535
    )
    ca_chain: constr(
        pattern=r"^[a-zA-Z0-9-_\+\/=\n ]+$", min_length=1, max_length=65535
    )
    private_key: constr(
        pattern=r"^[a-zA-Z0-9-_\+\/=\n ]+$", min_length=1, max_length=65535
    )
    cluster_id: int


class CertificateManagerUpdateRequest(BaseCoreApiModel):
    request_callback_url: Optional[AnyUrl] = None


class CertificateProviderNameEnum(StrEnum):
    LETS_ENCRYPT = "lets_encrypt"


class NodejsVersion(RootCoreApiModel):
    __hash__ = object.__hash__

    root: constr(pattern=r"^[0-9]{1,2}\.[0-9]{1,2}$")


class NodejsVersionIncludes(BaseCoreApiModel):
    pass


class NodejsVersionResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    major_release: conint(ge=0)
    minor_release: conint(ge=0)
    point_release: conint(ge=0)
    includes: NodejsVersionIncludes


class PhpVersionIncludes(BaseCoreApiModel):
    pass


class PhpVersionResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    version: str
    security_support_ends_at: datetime
    includes: PhpVersionIncludes


class WordpressVersionStabilityEnum(StrEnum):
    LATEST = "latest"
    OUTDATED = "outdated"
    INSECURE = "insecure"


class WordpressVersionIncludes(BaseCoreApiModel):
    pass


class WordpressVersionResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    version: str
    stability: WordpressVersionStabilityEnum
    includes: WordpressVersionIncludes


class ClusterIpAddress(BaseCoreApiModel):
    ip_address: Union[IPv6Address, IPv4Address]
    dns_name: Optional[str]
    l3_ddos_protection_enabled: bool = False


class ClusterIpAddresses(RootModelCollectionMixin, RootCoreApiModel):  # type: ignore[misc]
    root: Optional[Dict[str, Dict[str, List[ClusterIpAddress]]]] = None


class CronCreateRequest(BaseCoreApiModel):
    node_id: Optional[int]
    name: constr(pattern=r"^[a-z0-9-_]+$", min_length=1, max_length=64)
    unix_user_id: int
    command: constr(pattern=r"^[!-~](?:[ -~]*[!-~])?$", min_length=1, max_length=65535)
    email_address: Optional[EmailStr]
    schedule: str
    error_count: int = 1
    random_delay_max_seconds: int = 10
    timeout_seconds: Optional[int] = 600
    locking_enabled: bool = True
    is_active: bool = True
    memory_limit: Optional[conint(ge=256)] = None
    cpu_limit: Optional[int] = None


class CronUpdateRequest(BaseCoreApiModel):
    command: Optional[
        constr(pattern=r"^[!-~](?:[ -~]*[!-~])?$", min_length=1, max_length=65535)
    ] = None
    email_address: Optional[EmailStr] = None
    schedule: Optional[str] = None
    error_count: Optional[int] = None
    random_delay_max_seconds: Optional[int] = None
    timeout_seconds: Optional[int] = None
    locking_enabled: Optional[bool] = None
    is_active: Optional[bool] = None
    memory_limit: Optional[conint(ge=256)] = None
    cpu_limit: Optional[int] = None
    node_id: Optional[int] = None


class CustomConfigServerSoftwareNameEnum(StrEnum):
    NGINX = "nginx"


class CustomConfigSnippetTemplateNameEnum(StrEnum):
    LARAVEL = "Laravel"
    COMPRESSION = "Compression"
    BLITZ = "Blitz"
    WORDPRESS = "WordPress"
    CRAFT = "Craft"


class CustomConfigSnippetUpdateRequest(BaseCoreApiModel):
    contents: Optional[
        constr(pattern=r"^[ -~\n]+$", min_length=1, max_length=65535)
    ] = None
    is_default: Optional[bool] = None


class CustomConfigUpdateRequest(BaseCoreApiModel):
    contents: Optional[
        constr(pattern=r"^[ -~\n]+$", min_length=1, max_length=65535)
    ] = None


class CustomerIpAddressDatabase(BaseCoreApiModel):
    ip_address: Union[IPv6Address, IPv4Address]
    dns_name: Optional[str]


class CustomerIpAddresses(RootModelCollectionMixin, RootCoreApiModel):  # type: ignore[misc]
    root: Optional[Dict[str, Dict[str, List[CustomerIpAddressDatabase]]]] = None


class CustomerIncludes(BaseCoreApiModel):
    pass


class CustomerResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    identifier: constr(pattern=r"^[a-z0-9]+$", min_length=2, max_length=4)
    dns_subdomain: str
    is_internal: bool
    team_code: constr(pattern=r"^[A-Z0-9]+$", min_length=4, max_length=6)
    includes: CustomerIncludes


class DaemonCreateRequest(BaseCoreApiModel):
    name: constr(pattern=r"^[a-z0-9-_]+$", min_length=1, max_length=64)
    unix_user_id: int
    command: constr(pattern=r"^[!-~](?:[ -~]*[!-~])?$", min_length=1, max_length=65535)
    nodes_ids: List[int]
    memory_limit: Optional[conint(ge=256)] = None
    cpu_limit: Optional[int] = None


class DaemonUpdateRequest(BaseCoreApiModel):
    command: Optional[
        constr(pattern=r"^[!-~](?:[ -~]*[!-~])?$", min_length=1, max_length=65535)
    ] = None
    nodes_ids: Optional[List[int]] = None
    memory_limit: Optional[conint(ge=256)] = None
    cpu_limit: Optional[int] = None


class IdenticalTablesName(CoreApiModel, RootModel):
    root: constr(pattern=r"^[a-zA-Z0-9-_]+$", min_length=1, max_length=64)


class NotIdenticalTablesName(RootCoreApiModel):
    root: constr(pattern=r"^[a-zA-Z0-9-_]+$", min_length=1, max_length=64)


class OnlyLeftTablesName(RootCoreApiModel):
    root: constr(pattern=r"^[a-zA-Z0-9-_]+$", min_length=1, max_length=64)


class OnlyRightTablesName(RootCoreApiModel):
    root: constr(pattern=r"^[a-zA-Z0-9-_]+$", min_length=1, max_length=64)


class DatabaseComparison(BaseCoreApiModel):
    identical_tables_names: List[IdenticalTablesName]
    not_identical_tables_names: List[NotIdenticalTablesName]
    only_left_tables_names: List[OnlyLeftTablesName]
    only_right_tables_names: List[OnlyRightTablesName]


class DatabaseServerSoftwareNameEnum(StrEnum):
    MARIADB = "MariaDB"
    POSTGRESQL = "PostgreSQL"


class DatabaseUpdateRequest(BaseCoreApiModel):
    optimizing_enabled: Optional[bool] = None
    backups_enabled: Optional[bool] = None


class DatabaseUsageIncludes(BaseCoreApiModel):
    pass


class DatabaseUsageResource(BaseCoreApiModel):
    database_id: int
    usage: confloat(ge=0.0)
    timestamp: datetime
    includes: DatabaseUsageIncludes


class DaemonCpuUsageMetricResource(BaseCoreApiModel):
    daemon_name: str
    node_hostname: str
    timestamp: int
    value: float


class DaemonMemoryUsageMetricResource(BaseCoreApiModel):
    daemon_name: str
    node_hostname: str
    timestamp: int
    value: int


class DaemonsMetricsResource(BaseCoreApiModel):
    cpu_usages: List[DaemonCpuUsageMetricResource]
    memory_usages: List[DaemonMemoryUsageMetricResource]


class DatabaseUserCpuUsageMetricResource(BaseCoreApiModel):
    database_user_name: str
    node_hostname: str
    timestamp: int
    value: float


class DatabaseUserTotalConnectionMetricResource(BaseCoreApiModel):
    database_user_name: str
    node_hostname: str
    timestamp: int
    value: float


class DatabaseUsersMetricsResource(BaseCoreApiModel):
    total_connections: List[DatabaseUserTotalConnectionMetricResource]
    cpu_usages: List[DatabaseUserCpuUsageMetricResource]


class DatabaseUserUpdateRequest(BaseCoreApiModel):
    phpmyadmin_firewall_groups_ids: Optional[List[int]] = None
    password: Optional[constr(pattern=r"^[ -~]+$", min_length=24, max_length=255)] = (
        None
    )


class DetailMessage(BaseCoreApiModel):
    detail: constr(pattern=r"^[ -~]+$", min_length=1, max_length=255)


class DocumentRootFileSuffixEnum(StrEnum):
    PHP = "php"


class DomainRouterCategoryEnum(StrEnum):
    GRAFANA = "Grafana"
    SINGLESTORE_STUDIO = "SingleStore Studio"
    SINGLESTORE_API = "SingleStore API"
    METABASE = "Metabase"
    KIBANA = "Kibana"
    RABBITMQ_MANAGEMENT = "RabbitMQ Management"
    VIRTUAL_HOST = "Virtual Host"
    URL_REDIRECT = "URL Redirect"
    N8N = "n8n"


class DomainRouterUpdateRequest(BaseCoreApiModel):
    node_id: Optional[int] = None
    certificate_id: Optional[int] = None
    security_txt_policy_id: Optional[int] = None
    carbon_txt_id: Optional[int] = None
    firewall_groups_ids: Optional[List[int]] = None
    force_ssl: Optional[bool] = None
    quic_enabled: Optional[bool] = None
    is_standards_scan_enabled: Optional[bool] = None


class EncryptionTypeEnum(StrEnum):
    TLS = "TLS"
    SSL = "SSL"
    STARTTLS = "STARTTLS"


class FpmPoolCreateRequest(BaseCoreApiModel):
    name: constr(pattern=r"^[a-z0-9-_]+$", min_length=1, max_length=64)
    version: constr(pattern=r"^[0-9]{1,2}\.[0-9]{1,2}$", min_length=3, max_length=4)
    unix_user_id: int
    max_children: int = 25
    max_requests: int = 20
    process_idle_timeout: int = 10
    cpu_limit: Optional[int] = None
    log_slow_requests_threshold: Optional[int] = None
    is_namespaced: bool = True
    memory_limit: Optional[conint(ge=256)] = None


class FpmPoolUpdateRequest(BaseCoreApiModel):
    max_children: Optional[int] = None
    max_requests: Optional[int] = None
    process_idle_timeout: Optional[int] = None
    cpu_limit: Optional[int] = None
    log_slow_requests_threshold: Optional[int] = None
    is_namespaced: Optional[bool] = None
    memory_limit: Optional[conint(ge=256)] = None


class FtpUserCreateRequest(BaseCoreApiModel):
    username: constr(pattern=r"^[a-z0-9-_.@]+$", min_length=1, max_length=32)
    unix_user_id: int
    password: constr(pattern=r"^[ -~]+$", min_length=24, max_length=255)
    directory_path: Optional[str] = None


class FtpUserUpdateRequest(BaseCoreApiModel):
    password: Optional[constr(pattern=r"^[ -~]+$", min_length=24, max_length=255)] = (
        None
    )
    directory_path: Optional[str] = None


class FirewallGroupCreateRequest(BaseCoreApiModel):
    name: constr(pattern=r"^[a-z0-9_]+$", min_length=1, max_length=32)
    cluster_id: int
    ip_networks: List[str] = Field(
        ...,
        min_length=1,
    )


class FirewallGroupUpdateRequest(BaseCoreApiModel):
    ip_networks: Optional[List[str]] = None


class FirewallRuleExternalProviderNameEnum(StrEnum):
    ATLASSIAN = "Atlassian"
    AWS = "AWS"
    BUDDY = "Buddy"
    GOOGLE_CLOUD = "Google Cloud"


class FirewallRuleServiceNameEnum(StrEnum):
    SSH = "SSH"
    PROFTPD = "ProFTPD"
    NGINX = "nginx"
    APACHE = "Apache"


class HaproxyListenToNodeCreateRequest(BaseCoreApiModel):
    haproxy_listen_id: int
    node_id: int


class HttpRetryConditionEnum(StrEnum):
    CONNECTION_FAILURE = "Connection failure"
    EMPTY_RESPONSE = "Empty response"
    JUNK_RESPONSE = "Junk response"
    RESPONSE_TIMEOUT = "Response timeout"
    ZERO_RTT_REJECTED = "0-RTT rejected"
    HTTP_STATUS_401 = "HTTP status 401"
    HTTP_STATUS_403 = "HTTP status 403"
    HTTP_STATUS_404 = "HTTP status 404"
    HTTP_STATUS_408 = "HTTP status 408"
    HTTP_STATUS_425 = "HTTP status 425"
    HTTP_STATUS_500 = "HTTP status 500"
    HTTP_STATUS_501 = "HTTP status 501"
    HTTP_STATUS_502 = "HTTP status 502"
    HTTP_STATUS_503 = "HTTP status 503"
    HTTP_STATUS_504 = "HTTP status 504"


class HttpRetryProperties(BaseCoreApiModel):
    tries_amount: Optional[conint(ge=1, le=3)]
    tries_failover_amount: Optional[conint(ge=1, le=3)]
    conditions: List[HttpRetryConditionEnum]


class Iso3166Alpha2CountryCodeEnum(StrEnum):
    AF = "AF"
    AX = "AX"
    AL = "AL"
    DZ = "DZ"
    AS = "AS"
    AD = "AD"
    AO = "AO"
    AI = "AI"
    AQ = "AQ"
    AG = "AG"
    AR = "AR"
    AM = "AM"
    AW = "AW"
    AU = "AU"
    AT = "AT"
    AZ = "AZ"
    BS = "BS"
    BH = "BH"
    BD = "BD"
    BB = "BB"
    BY = "BY"
    BE = "BE"
    BZ = "BZ"
    BJ = "BJ"
    BM = "BM"
    BT = "BT"
    BO = "BO"
    BQ = "BQ"
    BA = "BA"
    BW = "BW"
    BV = "BV"
    BR = "BR"
    IO = "IO"
    BN = "BN"
    BG = "BG"
    BF = "BF"
    BI = "BI"
    CV = "CV"
    KH = "KH"
    CM = "CM"
    CA = "CA"
    KY = "KY"
    CF = "CF"
    TD = "TD"
    CL = "CL"
    CN = "CN"
    CX = "CX"
    CC = "CC"
    CO = "CO"
    KM = "KM"
    CG = "CG"
    CD = "CD"
    CK = "CK"
    CR = "CR"
    CI = "CI"
    HR = "HR"
    CU = "CU"
    CW = "CW"
    CY = "CY"
    CZ = "CZ"
    DK = "DK"
    DJ = "DJ"
    DM = "DM"
    DO = "DO"
    EC = "EC"
    EG = "EG"
    SV = "SV"
    GQ = "GQ"
    ER = "ER"
    EE = "EE"
    SZ = "SZ"
    ET = "ET"
    FK = "FK"
    FO = "FO"
    FJ = "FJ"
    FI = "FI"
    FR = "FR"
    GF = "GF"
    PF = "PF"
    TF = "TF"
    GA = "GA"
    GM = "GM"
    GE = "GE"
    DE = "DE"
    GH = "GH"
    GI = "GI"
    GR = "GR"
    GL = "GL"
    GD = "GD"
    GP = "GP"
    GU = "GU"
    GT = "GT"
    GG = "GG"
    GN = "GN"
    GW = "GW"
    GY = "GY"
    HT = "HT"
    HM = "HM"
    VA = "VA"
    HN = "HN"
    HK = "HK"
    HU = "HU"
    IS = "IS"
    IN = "IN"
    ID = "ID"
    IR = "IR"
    IQ = "IQ"
    IE = "IE"
    IM = "IM"
    IL = "IL"
    IT = "IT"
    JM = "JM"
    JP = "JP"
    JE = "JE"
    JO = "JO"
    KZ = "KZ"
    KE = "KE"
    KI = "KI"
    KP = "KP"
    KR = "KR"
    KW = "KW"
    KG = "KG"
    LA = "LA"
    LV = "LV"
    LB = "LB"
    LS = "LS"
    LR = "LR"
    LY = "LY"
    LI = "LI"
    LT = "LT"
    LU = "LU"
    MO = "MO"
    MG = "MG"
    MW = "MW"
    MY = "MY"
    MV = "MV"
    ML = "ML"
    MT = "MT"
    MH = "MH"
    MQ = "MQ"
    MR = "MR"
    MU = "MU"
    YT = "YT"
    MX = "MX"
    FM = "FM"
    MD = "MD"
    MC = "MC"
    MN = "MN"
    ME = "ME"
    MS = "MS"
    MA = "MA"
    MZ = "MZ"
    MM = "MM"
    NA = "NA"
    NR = "NR"
    NP = "NP"
    NL = "NL"
    NC = "NC"
    NZ = "NZ"
    NI = "NI"
    NE = "NE"
    NG = "NG"
    NU = "NU"
    NF = "NF"
    MK = "MK"
    MP = "MP"
    NO = "NO"
    OM = "OM"
    PK = "PK"
    PW = "PW"
    PS = "PS"
    PA = "PA"
    PG = "PG"
    PY = "PY"
    PE = "PE"
    PH = "PH"
    PN = "PN"
    PL = "PL"
    PT = "PT"
    PR = "PR"
    QA = "QA"
    RE = "RE"
    RO = "RO"
    RU = "RU"
    RW = "RW"
    BL = "BL"
    SH = "SH"
    KN = "KN"
    LC = "LC"
    MF = "MF"
    PM = "PM"
    VC = "VC"
    WS = "WS"
    SM = "SM"
    ST = "ST"
    SA = "SA"
    SN = "SN"
    RS = "RS"
    SC = "SC"
    SL = "SL"
    SG = "SG"
    SX = "SX"
    SK = "SK"
    SI = "SI"
    SB = "SB"
    SO = "SO"
    ZA = "ZA"
    GS = "GS"
    SS = "SS"
    ES = "ES"
    LK = "LK"
    SD = "SD"
    SR = "SR"
    SJ = "SJ"
    SE = "SE"
    CH = "CH"
    SY = "SY"
    TW = "TW"
    TJ = "TJ"
    TZ = "TZ"
    TH = "TH"
    TL = "TL"
    TG = "TG"
    TK = "TK"
    TO = "TO"
    TT = "TT"
    TN = "TN"
    TR = "TR"
    TM = "TM"
    TC = "TC"
    TV = "TV"
    UG = "UG"
    UA = "UA"
    AE = "AE"
    GB = "GB"
    US = "US"
    UM = "UM"
    UY = "UY"
    UZ = "UZ"
    VU = "VU"
    VE = "VE"
    VN = "VN"
    VG = "VG"
    VI = "VI"
    WF = "WF"
    EH = "EH"
    YE = "YE"
    ZM = "ZM"
    ZW = "ZW"


class HealthStatusEnum(StrEnum):
    UP = "up"
    MAINTENANCE = "maintenance"


class HostsEntryCreateRequest(BaseCoreApiModel):
    node_id: int
    host_name: str
    cluster_id: int


class HtpasswdFileCreateRequest(BaseCoreApiModel):
    unix_user_id: int


class HtpasswdUserCreateRequest(BaseCoreApiModel):
    username: constr(pattern=r"^[a-z0-9-_]+$", min_length=1, max_length=255)
    htpasswd_file_id: int
    password: constr(pattern=r"^[ -~]+$", min_length=24, max_length=255)


class HtpasswdUserUpdateRequest(BaseCoreApiModel):
    password: Optional[constr(pattern=r"^[ -~]+$", min_length=24, max_length=255)] = (
        None
    )


class IpAddressFamilyEnum(StrEnum):
    IPV6 = "IPv6"
    IPV4 = "IPv4"


class ProductTypeEnum(StrEnum):
    NODE = "Node"
    NODE_ADD_ON = "Node Add-On"
    INCOMING_IP_ADDRESS = "Incoming IP Address"
    OUTGOING_IP_ADDRESS = "Outgoing IP Address"


class LanguageCodeEnum(StrEnum):
    NL = "nl"
    EN = "en"


class LoadBalancingMethodEnum(StrEnum):
    ROUND_ROBIN = "Round Robin"
    SOURCE_IP_ADDRESS = "Source IP Address"


class LogMethodEnum(StrEnum):
    GET = "GET"
    POST = "POST"
    PUT = "PUT"
    PATCH = "PATCH"
    OPTIONS = "OPTIONS"
    DELETE = "DELETE"
    HEAD = "HEAD"


class LogSortOrderEnum(StrEnum):
    ASC = "ASC"
    DESC = "DESC"


class MailAccountCreateRequest(BaseCoreApiModel):
    local_part: constr(pattern=r"^[a-z0-9-.]+$", min_length=1, max_length=64)
    mail_domain_id: int
    password: constr(pattern=r"^[ -~]+$", min_length=6, max_length=255)
    quota: Optional[int] = None


class MailAccountUpdateRequest(BaseCoreApiModel):
    password: Optional[constr(pattern=r"^[ -~]+$", min_length=6, max_length=255)] = None
    quota: Optional[int] = None


class MailAccountUsageIncludes(BaseCoreApiModel):
    pass


class MailAccountUsageResource(BaseCoreApiModel):
    mail_account_id: int
    usage: confloat(ge=0.0)
    timestamp: datetime
    includes: MailAccountUsageIncludes


class MailAliasCreateRequest(BaseCoreApiModel):
    local_part: constr(pattern=r"^[a-z0-9-.]+$", min_length=1, max_length=64)
    mail_domain_id: int
    forward_email_addresses: List[EmailStr] = Field(
        ...,
        min_length=1,
    )


class MailAliasUpdateRequest(BaseCoreApiModel):
    forward_email_addresses: Optional[List[EmailStr]] = None


class MailDomainCreateRequest(BaseCoreApiModel):
    domain: str
    unix_user_id: int
    catch_all_forward_email_addresses: List[EmailStr] = Field(
        [],
    )
    is_local: bool = True


class MailDomainUpdateRequest(BaseCoreApiModel):
    catch_all_forward_email_addresses: Optional[List[EmailStr]] = None
    is_local: Optional[bool] = None


class MailHostnameCreateRequest(BaseCoreApiModel):
    domain: str
    cluster_id: int
    certificate_id: int


class MailHostnameUpdateRequest(BaseCoreApiModel):
    certificate_id: Optional[int] = None


class MariadbEncryptionKeyCreateRequest(BaseCoreApiModel):
    cluster_id: int


class MariadbPrivilegeEnum(StrEnum):
    ALL = "ALL"
    SELECT = "SELECT"


class MeilisearchEnvironmentEnum(StrEnum):
    PRODUCTION = "production"
    DEVELOPMENT = "development"


class NestedPathsDict(RootModelCollectionMixin, RootCoreApiModel):  # type: ignore[misc]
    root: Optional[Dict[str, Optional["NestedPathsDict"]]] = None


class NodeAddOnCreateRequest(BaseCoreApiModel):
    node_id: int
    product: constr(pattern=r"^[a-zA-Z0-9 ]+$", min_length=1, max_length=64)
    quantity: int


class NodeGroupEnum(StrEnum):
    ADMIN = "Admin"
    APACHE = "Apache"
    PROFTPD = "ProFTPD"
    NGINX = "nginx"
    DOVECOT = "Dovecot"
    MARIADB = "MariaDB"
    POSTGRESQL = "PostgreSQL"
    PHP = "PHP"
    PASSENGER = "Passenger"
    FAST_REDIRECT = "Fast Redirect"
    HAPROXY = "HAProxy"
    REDIS = "Redis"
    COMPOSER = "Composer"
    KERNELCARE = "KernelCare"
    IMAGEMAGICK = "ImageMagick"
    GNU_MAILUTILS = "GNU Mailutils"
    CLAMAV = "ClamAV"
    PUPPETEER = "Puppeteer"
    N8N = "n8n"
    LIBREOFFICE = "LibreOffice"
    GHOSTSCRIPT = "Ghostscript"
    FFMPEG = "FFmpeg"
    DOCKER = "Docker"
    PODMAN = 'Podman'
    MEILISEARCH = "Meilisearch"
    NEW_RELIC = "New Relic"
    MALDET = "maldet"
    NODEJS = "NodeJS"
    GRAFANA = "Grafana"
    SINGLESTORE = "SingleStore"
    METABASE = "Metabase"
    ELASTICSEARCH = "Elasticsearch"
    RABBITMQ = "RabbitMQ"


class NodeMariadbGroupProperties(BaseCoreApiModel):
    is_master: bool


class NodeRabbitmqGroupProperties(BaseCoreApiModel):
    is_master: bool


class NodeRedisGroupProperties(BaseCoreApiModel):
    is_master: bool


class NodePhpGroupProperties(BaseCoreApiModel):
    is_master: bool


class ObjectModelNameEnum(StrEnum):
    BORG_ARCHIVE = "BorgArchive"
    BORG_REPOSITORY = "BorgRepository"
    SERVICE_ACCOUNT_TO_CLUSTER = "ServiceAccountToCluster"
    REGION = "Region"
    SERVICE_ACCOUNT_TO_CUSTOMER = "ServiceAccountToCustomer"
    CLUSTER = "Cluster"
    CUSTOMER = "Customer"
    CMS = "Cms"
    FPM_POOL = "FpmPool"
    VIRTUAL_HOST = "VirtualHost"
    PASSENGER_APP = "PassengerApp"
    DATABASE = "Database"
    CERTIFICATE_MANAGER = "CertificateManager"
    BASIC_AUTHENTICATION_REALM = "BasicAuthenticationRealm"
    CRON = "Cron"
    DAEMON = "Daemon"
    MARIADB_ENCRYPTION_KEYS = "MariadbEncryptionKey"
    FIREWALL_RULE = "FirewallRule"
    HOSTS_ENTRY = "HostsEntry"
    NODE_ADD_ON = "NodeAddOn"
    IP_ADDRESS = "IpAddress"
    SECURITY_TXT_POLICY = "SecurityTxtPolicy"
    DATABASE_USER = "DatabaseUser"
    DATABASE_USER_GRANT = "DatabaseUserGrant"
    HTPASSWD_FILE = "HtpasswdFile"
    HTPASSWD_USER = "HtpasswdUser"
    MAIL_ACCOUNT = "MailAccount"
    MAIL_ALIASES = "MailAlias"
    MAIL_DOMAIN = "MailDomain"
    NODE = "Node"
    REDIS_INSTANCE = "RedisInstance"
    DOMAIN_ROUTER = "DomainRouter"
    MAIL_HOSTNAME = "MailHostname"
    CERTIFICATE = "Certificate"
    ROOT_SSH_KEY = "RootSshKey"
    SSH_KEY = "SshKey"
    BORG_REPOSITORY_SSH_KEY = "BorgRepositorySshKey"
    UNIX_USER = "UnixUser"
    UNIX_USER_RABBITMQ_CREDENTIALS = "UnixUserRabbitmqCredentials"
    CLUSTER_RABBITMQ_CREDENTIALS = "ClusterRabbitmqCredentials"
    SERVICE_ACCOUNT_RABBITMQ_CREDENTIALS = "ServiceAccountRabbitmqCredentials"
    HAPROXY_LISTEN = "HaproxyListen"
    HAPROXY_LISTEN_TO_NODE = "HaproxyListenToNode"
    URL_REDIRECT = "UrlRedirect"
    REGION_TO_CUSTOMER = "RegionToCustomer"
    SERVICE_ACCOUNT = "ServiceAccount"
    SERVICE_ACCOUNT_SERVER = "ServiceAccountServer"
    CUSTOM_CONFIG = "CustomConfig"
    CUSTOM_CONFIG_SNIPPET = "CustomConfigSnippet"
    FIREWALL_GROUP = "FirewallGroup"
    FTP_USER = "FtpUser"
    N8N_INSTANCE = "N8nInstance"
    CLUSTERS_PHP_PROPERTIES = "ClustersPhpProperties"
    CLUSTERS_NODEJS_PROPERTIES = "ClustersNodejsProperties"
    CLUSTERS_BORG_PROPERTIES = "ClustersBorgProperties"
    CLUSTERS_KERNELCARE_PROPERTIES = "ClustersKernelcareProperties"
    CLUSTERS_NEW_RELIC_PROPERTIES = "ClustersNewRelicProperties"
    CLUSTERS_REDIS_PROPERTIES = "ClustersRedisProperties"
    CLUSTERS_POSTGRESQL_PROPERTIES = "ClustersPostgresqlProperties"
    CLUSTERS_MARIADB_PROPERTIES = "ClustersMariadbProperties"
    CLUSTERS_MEILISEARCH_PROPERTIES = "ClustersMeilisearchProperties"
    CLUSTERS_GRAFANA_PROPERTIES = "ClustersGrafanaProperties"
    CLUSTERS_SINGLESTORE_PROPERTIES = "ClustersSinglestoreProperties"
    CLUSTERS_ELASTICSEARCH_PROPERTIES = "ClustersElasticsearchProperties"
    CLUSTERS_RABBITMQ_PROPERTIES = "ClustersRabbitmqProperties"
    CLUSTERS_METABASE_PROPERTIES = "ClustersMetabaseProperties"
    CLUSTERS_UNIX_USERS_PROPERTIES = "ClustersUnixUsersProperties"
    CLUSTERS_LOAD_BALANCING_PROPERTIES = "ClustersLoadBalancingProperties"
    CLUSTERS_FIREWALL_PROPERTIES = "ClustersFirewallProperties"
    CLUSTERS_OS_PROPERTIES = "ClustersOsProperties"
    PROJECT = "Project"
    PROJECT_ENVIRONMENT = "ProjectEnvironment"
    PRODUCT = "Product"
    TOMBSTONE = "Tombstone"
    MALWARE = "Malware"
    CARBON_TXT = "CarbonTxt"
    SCHEDULED_ACTION = "ScheduledAction"
    MAINTENANCE_CAMPAIGN = "Maintenance campaign"


class PhpExtensionEnum(StrEnum):
    REDIS = "redis"
    IMAGICK = "imagick"
    SQLITE3 = "sqlite3"
    INTL = "intl"
    BCMATH = "bcmath"
    XDEBUG = "xdebug"
    PGSQL = "pgsql"
    SSH2 = "ssh2"
    LDAP = "ldap"
    MCRYPT = "mcrypt"
    XMLRPC = "xmlrpc"
    APCU = "apcu"
    TIDEWAYS = "tideways"
    SQLSRV = "sqlsrv"
    GMP = "gmp"
    VIPS = "vips"
    EXCIMER = "excimer"
    MAILPARSE = "mailparse"
    UV = "uv"
    AMQP = "amqp"
    MONGODB = "mongodb"


class PhpSettings(BaseCoreApiModel):
    apc_enable_cli: bool = False
    opcache_file_cache: bool = False
    opcache_validate_timestamps: bool = True
    short_open_tag: bool = False
    session_gc_maxlifetime: conint(ge=1440, le=14400) = 1440
    error_reporting: constr(pattern=r"^[A-Z&~_ ]+$", min_length=1, max_length=255) = (
        Field(
            "E_ALL & ~E_DEPRECATED & ~E_STRICT",
        )
    )
    opcache_memory_consumption: conint(ge=192, le=1024) = 192
    opcache_interned_strings_buffer: conint(ge=8, le=4095) = 8
    max_execution_time: conint(ge=30, le=120) = 120
    max_file_uploads: conint(ge=100, le=1000) = 100
    memory_limit: conint(ge=256, le=4096) = 256
    post_max_size: conint(ge=32, le=256) = 32
    upload_max_filesize: conint(ge=32, le=256) = 32
    tideways_api_key: Optional[
        constr(pattern=r"^[a-zA-Z0-9_]+$", min_length=16, max_length=32)
    ] = None
    tideways_sample_rate: Optional[conint(ge=1, le=100)] = None
    newrelic_browser_monitoring_auto_instrument: bool = True


class FpmPoolPhpSettings(BaseCoreApiModel):
    apc_enable_cli: bool | None = None
    opcache_file_cache: bool | None = None
    opcache_validate_timestamps: bool | None = None
    short_open_tag: bool | None = None
    session_gc_maxlifetime: conint(ge=1440, le=14400) | None = None
    error_reporting: (
        constr(pattern=r"^[A-Z&~_ ]+$", min_length=1, max_length=255) | None
    ) = None
    opcache_memory_consumption: conint(ge=192, le=1024) | None = None
    opcache_interned_strings_buffer: int | None = None
    max_execution_time: conint(ge=30, le=120) | None = None
    max_file_uploads: conint(ge=100, le=1000) | None = None
    memory_limit: conint(ge=256, le=4096) | None = None
    post_max_size: conint(ge=32, le=256) | None = None
    upload_max_filesize: conint(ge=32, le=256) | None = None
    tideways_api_key: (
        constr(pattern=r"^[a-zA-Z0-9_]+$", min_length=16, max_length=32) | None
    ) = None
    tideways_sample_rate: conint(ge=1, le=100) | None = None
    newrelic_browser_monitoring_auto_instrument: bool | None = None


class PassengerAppTypeEnum(StrEnum):
    NODEJS = "NodeJS"


class PassengerEnvironmentEnum(StrEnum):
    PRODUCTION = "Production"
    DEVELOPMENT = "Development"


class RedisEvictionPolicyEnum(StrEnum):
    VOLATILE_TTL = "volatile-ttl"
    VOLATILE_RANDOM = "volatile-random"
    ALLKEYS_RANDOM = "allkeys-random"
    VOLATILE_LFU = "volatile-lfu"
    VOLATILE_LRU = "volatile-lru"
    ALLKEYS_LFU = "allkeys-lfu"
    ALLKEYS_LRU = "allkeys-lru"
    NOEVICTION = "noeviction"


class N8nInstanceCreateRequest(BaseCoreApiModel):
    name: constr(pattern=r"^[a-z0-9-_]+$", min_length=1, max_length=64)
    domain: str
    cluster_id: int


class N8nInstanceUpdateRequest(BaseCoreApiModel):
    domain: str | None = None


class N8nInstancesSearchRequest(BaseCoreApiModel):
    name: str | None = None
    domain: str | None = None
    cluster_id: int | None = None


class RedisInstanceCreateRequest(BaseCoreApiModel):
    name: constr(pattern=r"^[a-z0-9-_]+$", min_length=1, max_length=64)
    cluster_id: int
    password: constr(pattern=r"^[a-zA-Z0-9]+$", min_length=24, max_length=255)
    memory_limit: conint(ge=8)
    max_databases: int = 16
    eviction_policy: RedisEvictionPolicyEnum = RedisEvictionPolicyEnum.ALLKEYS_LFU


class RedisInstanceUpdateRequest(BaseCoreApiModel):
    password: Optional[
        constr(pattern=r"^[a-zA-Z0-9]+$", min_length=24, max_length=255)
    ] = None
    memory_limit: Optional[conint(ge=8)] = None
    max_databases: Optional[int] = None
    eviction_policy: Optional[RedisEvictionPolicyEnum] = None


class RootSshKeyCreatePrivateRequest(BaseCoreApiModel):
    name: constr(pattern=r"^[a-zA-Z0-9-_]+$", min_length=1, max_length=64)
    cluster_id: int
    private_key: str


class RootSshKeyCreatePublicRequest(BaseCoreApiModel):
    name: constr(pattern=r"^[a-zA-Z0-9-_]+$", min_length=1, max_length=64)
    cluster_id: int
    public_key: str


class SshKeyCreatePrivateRequest(BaseCoreApiModel):
    name: constr(pattern=r"^[a-zA-Z0-9-_]+$", min_length=1, max_length=128)
    unix_user_id: int
    private_key: str


class SshKeyCreatePublicRequest(BaseCoreApiModel):
    name: constr(pattern=r"^[a-zA-Z0-9-_]+$", min_length=1, max_length=128)
    unix_user_id: int
    public_key: str


class SecurityTxtPolicyCreateRequest(BaseCoreApiModel):
    name: constr(pattern=r"^[a-zA-Z0-9-_ ]+$", min_length=1, max_length=32)
    cluster_id: int
    is_default: bool
    expires_timestamp: datetime
    email_contacts: List[EmailStr]
    url_contacts: List[AnyUrl]
    encryption_key_urls: List[AnyUrl] = Field(
        [],
    )
    acknowledgment_urls: List[AnyUrl] = Field(
        [],
    )
    policy_urls: List[AnyUrl] = Field(
        [],
    )
    opening_urls: List[AnyUrl] = Field(
        [],
    )
    preferred_languages: List[LanguageCodeEnum] = Field(
        [],
    )


class SecurityTxtPolicyUpdateRequest(BaseCoreApiModel):
    name: constr(pattern=r"^[a-zA-Z0-9-_ ]+$", min_length=1, max_length=32)
    is_default: Optional[bool] = None
    expires_timestamp: Optional[datetime] = None
    email_contacts: Optional[List[EmailStr]] = None
    url_contacts: Optional[List[AnyUrl]] = None
    encryption_key_urls: Optional[List[AnyUrl]] = None
    acknowledgment_urls: Optional[List[AnyUrl]] = None
    policy_urls: Optional[List[AnyUrl]] = None
    opening_urls: Optional[List[AnyUrl]] = None
    preferred_languages: Optional[List[LanguageCodeEnum]] = None


class ServiceAccountGroupEnum(StrEnum):
    SECURITY_TXT_POLICY_SERVER = "Security TXT Policy Server"
    CARBON_TXT_SERVER = "Carbon TXT Server"
    LOAD_BALANCER = "Load Balancer"
    BORG = "Borg"
    MAIL_PROXY = "Mail Proxy"
    MAIL_GATEWAY = "Mail Gateway"
    INTERNET_ROUTER = "Internet Router"
    PHPMYADMIN = "phpMyAdmin"


class ShellNameEnum(StrEnum):
    BASH = "Bash"
    NOLOGIN = "nologin"


class RegionIncludes(BaseCoreApiModel):
    pass


class RegionResource(BaseCoreApiModel):
    id: int
    name: constr(pattern=r"^[A-Z0-9-]+$", min_length=1, max_length=32)
    timezone: constr(min_length=1)
    iso_3166_alpha_2_country_code: Iso3166Alpha2CountryCodeEnum
    includes: RegionIncludes


class StatusCodeEnum(IntEnum):
    INTEGER_301 = 301
    INTEGER_302 = 302
    INTEGER_303 = 303
    INTEGER_307 = 307
    INTEGER_308 = 308


class TaskCollectionCallback(BaseCoreApiModel):
    task_collection_uuid: UUID4
    success: bool


class TaskCollectionTypeEnum(StrEnum):
    ASYNCHRONOUS = "asynchronous"


class TaskStateEnum(StrEnum):
    PENDING = "pending"
    STARTED = "started"
    SUCCESS = "success"
    FAILURE = "failure"
    RETRY = "retry"
    REVOKED = "revoked"


class TemporaryFtpUserCreateRequest(BaseCoreApiModel):
    unix_user_id: int
    node_id: int


class TemporaryFtpUserResource(BaseCoreApiModel):
    username: constr(pattern=r"^[a-z0-9-_]+$", min_length=1, max_length=32)
    password: constr(pattern=r"^[ -~]+$", min_length=24, max_length=255)
    file_manager_url: AnyUrl


class TokenTypeEnum(StrEnum):
    BEARER = "bearer"


class UnixUserComparison(BaseCoreApiModel):
    not_identical_paths: NestedPathsDict
    only_left_files_paths: NestedPathsDict
    only_right_files_paths: NestedPathsDict
    only_left_directories_paths: NestedPathsDict
    only_right_directories_paths: NestedPathsDict


class UnixUserCreateRequest(BaseCoreApiModel):
    username: constr(pattern=r"^[a-z0-9-_]+$", min_length=1, max_length=32)
    virtual_hosts_directory: Optional[str] = None
    mail_domains_directory: Optional[str] = None
    cluster_id: int
    password: Optional[constr(pattern=r"^[ -~]+$", min_length=24, max_length=255)]
    shell_name: ShellNameEnum = ShellNameEnum.BASH
    record_usage_files: bool = False
    default_php_version: Optional[
        constr(pattern=r"^[0-9]{1,2}\.[0-9]{1,2}$", min_length=3, max_length=4)
    ] = None
    default_nodejs_version: Optional[constr(pattern=r"^[0-9]{1,2}\.[0-9]{1,2}$")] = None
    description: Optional[
        constr(pattern=r"^[a-zA-Z0-9-_ ]+$", min_length=1, max_length=255)
    ] = None
    shell_is_namespaced: bool = True
    create_borg_repository: bool = False


class UnixUserHomeDirectoryEnum(StrEnum):
    VAR_WWW_VHOSTS = "/var/www/vhosts"
    VAR_WWW = "/var/www"
    HOME = "/home"
    MNT_MAIL = "/mnt/mail"
    MNT_BACKUPS = "/mnt/backups"


class UnixUserUpdateRequest(BaseCoreApiModel):
    password: Optional[constr(pattern=r"^[ -~]+$", min_length=24, max_length=255)] = (
        None
    )
    shell_name: Optional[ShellNameEnum] = None
    record_usage_files: Optional[bool] = None
    default_php_version: Optional[
        constr(pattern=r"^[0-9]{1,2}\.[0-9]{1,2}$", min_length=3, max_length=4)
    ] = None
    default_nodejs_version: Optional[constr(pattern=r"^[0-9]{1,2}\.[0-9]{1,2}$")] = None
    description: Optional[
        constr(pattern=r"^[a-zA-Z0-9-_ ]+$", min_length=1, max_length=255)
    ] = None
    shell_is_namespaced: Optional[bool] = None


class UnixUserUsageFile(BaseCoreApiModel):
    path: str
    size: confloat(ge=0.0)


class UnixUserUsageIncludes(BaseCoreApiModel):
    pass


class UnixUserUsageResource(BaseCoreApiModel):
    unix_user_id: int
    usage: confloat(ge=0.0)
    files: Optional[List[UnixUserUsageFile]]
    timestamp: datetime
    includes: UnixUserUsageIncludes


class UnixUsersHomeDirectoryUsageIncludes(BaseCoreApiModel):
    pass


class UnixUsersHomeDirectoryUsageResource(BaseCoreApiModel):
    cluster_id: int
    usage: confloat(ge=0.0)
    timestamp: datetime
    includes: UnixUsersHomeDirectoryUsageIncludes


class UrlRedirectCreateRequest(BaseCoreApiModel):
    domain: str
    cluster_id: int
    server_aliases: List[str]
    destination_url: AnyUrl
    status_code: StatusCodeEnum = StatusCodeEnum.INTEGER_301
    keep_query_parameters: bool = True
    keep_path: bool = True
    description: Optional[
        constr(pattern=r"^[a-zA-Z0-9-_ ]+$", min_length=1, max_length=255)
    ]


class UrlRedirectUpdateRequest(BaseCoreApiModel):
    server_aliases: Optional[List[str]] = None
    destination_url: Optional[AnyUrl] = None
    status_code: Optional[StatusCodeEnum] = None
    keep_query_parameters: Optional[bool] = None
    keep_path: Optional[bool] = None
    description: Optional[
        constr(pattern=r"^[a-zA-Z0-9-_ ]+$", min_length=1, max_length=255)
    ] = None


class ValidationError(BaseCoreApiModel):
    loc: List[Union[str, int]]
    msg: str
    type: str
    input: Optional[Any] = None
    ctx: Optional[Dict[str, Any]] = None


class VirtualHostDocumentRoot(BaseCoreApiModel):
    contains_files: Dict[str, bool]


class VirtualHostServerSoftwareNameEnum(StrEnum):
    APACHE = "Apache"
    NGINX = "nginx"


class VirtualHostUpdateRequest(BaseCoreApiModel):
    domain: Optional[str] = None
    server_aliases: Optional[List[str]] = None
    document_root: Optional[str] = None
    fpm_pool_id: Optional[int] = None
    passenger_app_id: Optional[int] = None
    custom_config: Optional[
        constr(pattern=r"^[ -~\n]+$", min_length=1, max_length=65535)
    ] = None
    allow_override_directives: Optional[List[AllowOverrideDirectiveEnum]] = None
    allow_override_option_directives: Optional[
        List[AllowOverrideOptionDirectiveEnum]
    ] = None
    server_software_name: Optional[VirtualHostServerSoftwareNameEnum] = None


class BorgArchiveContent(BaseCoreApiModel):
    object_type: BorgArchiveContentObjectTypeEnum
    symbolic_mode: str
    username: str
    group_name: str
    path: str
    link_target: Optional[str]
    modification_time: datetime
    size: Optional[conint(ge=0)]


class CmsCreateRequest(BaseCoreApiModel):
    software_name: CmsSoftwareNameEnum
    virtual_host_id: int


class CmsOption(BaseCoreApiModel):
    value: conint(ge=0, le=1)
    name: CmsOptionNameEnum


class CertificateManagerCreateRequest(BaseCoreApiModel):
    common_names: List[str] = Field(
        ...,
        min_length=1,
    )
    provider_name: CertificateProviderNameEnum = (
        CertificateProviderNameEnum.LETS_ENCRYPT
    )
    cluster_id: int
    request_callback_url: Optional[AnyUrl] = None


class ClusterCreateRequest(BaseCoreApiModel):
    customer_id: int
    region_id: int
    description: constr(pattern=r"^[a-zA-Z0-9-_. ]+$", min_length=1, max_length=255)
    nfs_enabled: bool
    email_address: EmailStr
    cephfs_enabled: Optional[bool] = None


class ClusterIpAddressCreateRequest(BaseCoreApiModel):
    service_account_name: str
    dns_name: str
    address_family: IpAddressFamilyEnum


class ClusterIncludes(BaseCoreApiModel):
    region: Optional[RegionResource]
    customer: Optional[CustomerResource]


class CreationStatusEnum(StrEnum):
    CREATING = 'Creating'
    FAILED = 'Failed'
    SUCCEEDED = 'Succeeded'


class ClusterResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    name: constr(pattern=r"^[a-z0-9-.]+$", min_length=1, max_length=64)
    customer_id: int
    region_id: int
    description: constr(pattern=r"^[a-zA-Z0-9-_. ]+$", min_length=1, max_length=255)
    includes: ClusterIncludes
    nfs_enabled: bool
    creation_status: CreationStatusEnum
    is_ready: bool
    create_task_collection_uuid: Optional[UUID4]
    last_health_checks_refresh_task_collection_uuid: Optional[UUID4]
    cephfs_enabled: bool | None = None


class ClusterUpdateRequest(BaseCoreApiModel):
    description: Optional[
        constr(pattern=r"^[a-zA-Z0-9-_. ]+$", min_length=1, max_length=255)
    ] = None


class ClustersCommonProperties(BaseCoreApiModel):
    imap_hostname: str
    imap_port: int
    imap_encryption: EncryptionTypeEnum
    smtp_hostname: str
    smtp_port: int
    smtp_encryption: EncryptionTypeEnum
    pop3_hostname: str
    pop3_port: int
    pop3_encryption: EncryptionTypeEnum
    phpmyadmin_url: AnyUrl


class CustomConfigCreateRequest(BaseCoreApiModel):
    name: constr(pattern=r"^[a-z0-9-_]+$", min_length=1, max_length=128)
    server_software_name: CustomConfigServerSoftwareNameEnum
    cluster_id: int
    contents: constr(pattern=r"^[ -~\n]+$", min_length=1, max_length=65535)


class CustomConfigIncludes(BaseCoreApiModel):
    cluster: Optional[ClusterResource]


class CustomConfigResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    name: constr(pattern=r"^[a-z0-9-_]+$", min_length=1, max_length=128)
    cluster_id: int
    contents: constr(pattern=r"^[ -~\n]+$", min_length=1, max_length=65535)
    server_software_name: CustomConfigServerSoftwareNameEnum
    deployment_status: DeploymentStatusEnum
    includes: CustomConfigIncludes


class CustomConfigSnippetCreateFromContentsRequest(BaseCoreApiModel):
    name: constr(pattern=r"^[a-z0-9-_]+$", min_length=1, max_length=128)
    server_software_name: VirtualHostServerSoftwareNameEnum
    cluster_id: int
    is_default: bool = False
    contents: constr(pattern=r"^[ -~\n]+$", min_length=1, max_length=65535)


class CustomConfigSnippetCreateFromTemplateRequest(BaseCoreApiModel):
    name: constr(pattern=r"^[a-z0-9-_]+$", min_length=1, max_length=128)
    server_software_name: VirtualHostServerSoftwareNameEnum
    cluster_id: int
    is_default: bool = False
    template_name: CustomConfigSnippetTemplateNameEnum


class CustomConfigSnippetIncludes(BaseCoreApiModel):
    cluster: Optional[ClusterResource]


class CustomConfigSnippetResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    name: constr(pattern=r"^[a-z0-9-_]+$", min_length=1, max_length=128)
    server_software_name: VirtualHostServerSoftwareNameEnum
    contents: constr(pattern=r"^[ -~\n]+$", min_length=1, max_length=65535)
    cluster_id: int
    is_default: bool
    deployment_status: DeploymentStatusEnum
    includes: CustomConfigSnippetIncludes


class CustomerIpAddressCreateRequest(BaseCoreApiModel):
    service_account_name: str
    dns_name: str
    address_family: IpAddressFamilyEnum


class DatabaseCreateRequest(BaseCoreApiModel):
    name: constr(pattern=r"^[a-z0-9-_]+$", min_length=1, max_length=63)
    server_software_name: DatabaseServerSoftwareNameEnum
    cluster_id: int
    optimizing_enabled: bool = False
    backups_enabled: bool = True
    create_borg_repository: bool = False


class DatabaseIncludes(BaseCoreApiModel):
    cluster: Optional[ClusterResource]


class DatabaseResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    name: constr(pattern=r"^[a-z0-9-_]+$", min_length=1, max_length=63)
    server_software_name: DatabaseServerSoftwareNameEnum
    cluster_id: int
    optimizing_enabled: bool
    backups_enabled: bool
    deployment_status: DeploymentStatusEnum
    project_environment_id: int | None
    includes: DatabaseIncludes


class DatabaseUserCreateRequest(BaseCoreApiModel):
    password: constr(pattern=r"^[ -~]+$", min_length=24, max_length=255)
    name: constr(pattern=r"^[a-z0-9-_]+$", min_length=1, max_length=63)
    server_software_name: DatabaseServerSoftwareNameEnum
    cluster_id: int
    phpmyadmin_firewall_groups_ids: Optional[List[int]] = None


class DatabaseUserGrantCreateRequest(BaseCoreApiModel):
    database_id: int
    database_user_id: int
    table_name: Optional[
        constr(pattern=r"^[a-zA-Z0-9-_]+$", min_length=1, max_length=64)
    ]
    privilege_name: MariadbPrivilegeEnum


class DatabaseUserIncludes(BaseCoreApiModel):
    cluster: Optional[ClusterResource]


class DatabaseUserResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    name: constr(pattern=r"^[a-z0-9-_]+$", min_length=1, max_length=63)
    server_software_name: DatabaseServerSoftwareNameEnum
    host: Optional[str]
    cluster_id: int
    phpmyadmin_firewall_groups_ids: Optional[List[int]]
    deployment_status: DeploymentStatusEnum
    includes: DatabaseUserIncludes


class FirewallGroupIncludes(BaseCoreApiModel):
    cluster: Optional[ClusterResource]


class FirewallGroupResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    name: constr(pattern=r"^[a-z0-9_]+$", min_length=1, max_length=32)
    cluster_id: int
    ip_networks: List[str] = Field(
        ...,
        min_length=1,
    )
    deployment_status: DeploymentStatusEnum
    includes: FirewallGroupIncludes


class FirewallRuleCreateRequest(BaseCoreApiModel):
    node_id: int
    firewall_group_id: Optional[int]
    external_provider_name: Optional[FirewallRuleExternalProviderNameEnum]
    service_name: Optional[FirewallRuleServiceNameEnum]
    haproxy_listen_id: Optional[int]
    port: Optional[int]


class HaproxyListenCreateRequest(BaseCoreApiModel):
    name: constr(pattern=r"^[a-z_]+$", min_length=1, max_length=64)
    cluster_id: int
    nodes_group: NodeGroupEnum
    nodes_ids: Optional[List[int]] = None
    port: Optional[int]
    socket_path: Optional[str]
    load_balancing_method: LoadBalancingMethodEnum = Field(
        LoadBalancingMethodEnum.SOURCE_IP_ADDRESS,
    )
    destination_cluster_id: int


class HaproxyListenIncludes(BaseCoreApiModel):
    destination_cluster: Optional[ClusterResource]
    cluster: Optional[ClusterResource]


class HaproxyListenResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    name: constr(pattern=r"^[a-z_]+$", min_length=1, max_length=64)
    cluster_id: int
    nodes_group: NodeGroupEnum
    nodes_ids: Optional[List[int]]
    port: Optional[int]
    socket_path: Optional[str]
    load_balancing_method: Optional[LoadBalancingMethodEnum] = (
        LoadBalancingMethodEnum.SOURCE_IP_ADDRESS
    )
    destination_cluster_id: int
    deployment_status: DeploymentStatusEnum
    includes: HaproxyListenIncludes


class HTTPValidationError(BaseCoreApiModel):
    detail: Optional[List[ValidationError]] = None


class HealthResource(BaseCoreApiModel):
    status: HealthStatusEnum


class ProductResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    external_id: UUID4
    name: constr(pattern=r"^[a-zA-Z0-9 ]+$", min_length=1, max_length=64)
    identifier: constr(pattern=r"^[a-zA-Z0-9- ]+$", min_length=1, max_length=64)
    type: ProductTypeEnum
    memory_mib: Optional[int]
    cpu_cores: Optional[int]
    disk_gib: Optional[int]
    bulk_disk_gib: Optional[int]
    allow_upgrade_to: List[str]
    allow_downgrade_to: List[str]
    price: confloat(ge=0.0)
    period: constr(pattern=r"^[A-Z0-9]+$", min_length=2, max_length=2)
    currency: constr(pattern=r"^[A-Z]+$", min_length=3, max_length=3)


class VirtualHostAccessLogResource(BaseCoreApiModel):
    remote_address: str
    raw_message: constr(min_length=1, max_length=65535)
    method: Optional[LogMethodEnum] = None
    uri: Optional[constr(min_length=1, max_length=65535)] = None
    timestamp: datetime
    status_code: int
    bytes_sent: conint(ge=0)


class VirtualHostErrorLogResource(BaseCoreApiModel):
    remote_address: str
    raw_message: constr(min_length=1, max_length=65535)
    method: Optional[LogMethodEnum] = None
    uri: Optional[constr(min_length=1, max_length=65535)] = None
    timestamp: datetime
    error_message: constr(min_length=1, max_length=65535)


class MariadbEncryptionKeyIncludes(BaseCoreApiModel):
    cluster: Optional[ClusterResource]


class MariadbEncryptionKeyResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    identifier: int
    key: constr(pattern=r"^[a-z0-9]+$", min_length=64, max_length=64)
    cluster_id: int
    deployment_status: DeploymentStatusEnum
    includes: MariadbEncryptionKeyIncludes


class NodeGroupDependency(BaseCoreApiModel):
    is_dependency: bool
    impact: Optional[str]
    reason: str
    group: NodeGroupEnum


class NodeGroupsProperties(BaseCoreApiModel):
    Redis: Optional[NodeRedisGroupProperties]
    MariaDB: Optional[NodeMariadbGroupProperties]
    RabbitMQ: Optional[NodeRabbitmqGroupProperties]
    PHP: Optional[NodePhpGroupProperties]


class NodeIncludes(BaseCoreApiModel):
    cluster: Optional[ClusterResource]


class NodeResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    hostname: str
    product: constr(pattern=r"^[a-zA-Z0-9 ]+$", min_length=1, max_length=64)
    cluster_id: int
    groups: List[NodeGroupEnum]
    comment: Optional[
        constr(pattern=r"^[a-zA-Z0-9-_ ]+$", min_length=1, max_length=255)
    ]
    load_balancer_health_checks_groups_pairs: Dict[NodeGroupEnum, List[NodeGroupEnum]]
    groups_properties: NodeGroupsProperties
    is_ready: bool
    creation_status: CreationStatusEnum
    create_task_collection_uuid: Optional[UUID4]
    deployment_status: DeploymentStatusEnum
    includes: NodeIncludes


class NodeUpdateRequest(BaseCoreApiModel):
    comment: Optional[
        constr(pattern=r"^[a-zA-Z0-9-_ ]+$", min_length=1, max_length=255)
    ] = None
    load_balancer_health_checks_groups_pairs: Optional[
        Dict[NodeGroupEnum, List[NodeGroupEnum]]
    ] = None


class PassengerAppCreateNodejsRequest(BaseCoreApiModel):
    name: constr(pattern=r"^[a-z0-9-_]+$", min_length=1, max_length=64)
    app_root: str
    unix_user_id: int
    environment: PassengerEnvironmentEnum
    environment_variables: Dict[
        constr(pattern=r"^[A-Za-z_]+$"), constr(pattern=r"^[ -~]+$")
    ] = {}
    max_pool_size: int = 10
    max_requests: int = 2000
    pool_idle_time: int = 10
    is_namespaced: bool = True
    cpu_limit: Optional[int] = None
    nodejs_version: constr(pattern=r"^[0-9]{1,2}\.[0-9]{1,2}$")
    startup_file: str


class PassengerAppUpdateRequest(BaseCoreApiModel):
    environment: Optional[PassengerEnvironmentEnum] = None
    environment_variables: Optional[
        Dict[constr(pattern=r"^[A-Za-z_]+$"), constr(pattern=r"^[ -~]+$")]
    ] = None
    max_pool_size: Optional[int] = None
    max_requests: Optional[int] = None
    pool_idle_time: Optional[int] = None
    is_namespaced: Optional[bool] = None
    cpu_limit: Optional[int] = None
    nodejs_version: Optional[constr(pattern=r"^[0-9]{1,2}\.[0-9]{1,2}$")] = None
    startup_file: Optional[str] = None


class RedisInstanceIncludes(BaseCoreApiModel):
    cluster: Optional[ClusterResource]


class RedisInstanceResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    port: int
    name: constr(pattern=r"^[a-z0-9-_]+$", min_length=1, max_length=64)
    cluster_id: int
    password: constr(pattern=r"^[a-zA-Z0-9]+$", min_length=24, max_length=255)
    memory_limit: conint(ge=8)
    max_databases: int
    eviction_policy: RedisEvictionPolicyEnum
    deployment_status: DeploymentStatusEnum
    project_environment_id: int | None
    includes: RedisInstanceIncludes


class RootSshKeyIncludes(BaseCoreApiModel):
    cluster: Optional[ClusterResource]


class RootSshKeyResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    cluster_id: int
    public_key: Optional[str]
    private_key: Optional[str]
    name: constr(pattern=r"^[a-zA-Z0-9-_]+$", min_length=1, max_length=64)
    deployment_status: DeploymentStatusEnum
    includes: RootSshKeyIncludes


class SecurityTxtPolicyIncludes(BaseCoreApiModel):
    cluster: Optional[ClusterResource]


class SecurityTxtPolicyResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    cluster_id: int
    name: constr(pattern=r"^[a-zA-Z0-9-_ ]+$", min_length=1, max_length=32)
    is_default: bool
    expires_timestamp: datetime
    email_contacts: List[EmailStr]
    url_contacts: List[AnyUrl]
    encryption_key_urls: List[AnyUrl]
    acknowledgment_urls: List[AnyUrl]
    policy_urls: List[AnyUrl]
    opening_urls: List[AnyUrl]
    preferred_languages: List[LanguageCodeEnum]
    deployment_status: DeploymentStatusEnum
    includes: SecurityTxtPolicyIncludes


class TaskCollectionIncludes(BaseCoreApiModel):
    cluster: Optional[ClusterResource]


class TaskCollectionResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    objects_ids: List[int]
    object_model_name: ObjectModelNameEnum
    uuid: UUID4
    description: constr(pattern=r"^[ -~]+$", min_length=1, max_length=65535)
    collection_type: TaskCollectionTypeEnum
    request_id: UUID4 | None
    cluster_id: Optional[int]
    sends_notification: bool
    reference: constr(pattern=r"^[a-zA-Z0-9-_ ]+$", min_length=1, max_length=255)
    includes: TaskCollectionIncludes


class NotifyOnFailureEnum(StrEnum):
    EMAIL = "email"
    NONE = "none"
    TICKET = "ticket"


class TaskResult(BaseCoreApiModel):
    description: constr(pattern=r"^[ -~]+$", min_length=1, max_length=65535)
    uuid: UUID4
    message: Optional[str]
    state: TaskStateEnum
    retries: conint(ge=0)
    notify_on_failure: NotifyOnFailureEnum
    free_form_data: Dict[str, Any]
    started_at: datetime | None = None
    completed_at: datetime | None = None
    duration_human_readable: str | None = None


class TokenResource(BaseCoreApiModel):
    access_token: constr(pattern=r"^[ -~]+$", min_length=1)
    token_type: TokenTypeEnum
    expires_in: int


class UnixUserIncludes(BaseCoreApiModel):
    cluster: Optional[ClusterResource] = None


class UnixUserResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    username: constr(pattern=r"^[a-z0-9-_]+$", min_length=1, max_length=32)
    unix_id: int
    home_directory: str
    ssh_directory: str
    virtual_hosts_directory: Optional[str]
    mail_domains_directory: Optional[str]
    cluster_id: int
    shell_name: ShellNameEnum
    record_usage_files: bool
    default_php_version: Optional[str]
    default_nodejs_version: Optional[constr(pattern=r"^[0-9]{1,2}\.[0-9]{1,2}$")]
    description: Optional[
        constr(pattern=r"^[a-zA-Z0-9-_ ]+$", min_length=1, max_length=255)
    ]
    shell_is_namespaced: bool
    deployment_status: DeploymentStatusEnum
    includes: UnixUserIncludes


class UrlRedirectIncludes(BaseCoreApiModel):
    cluster: Optional[ClusterResource]


class UrlRedirectResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    domain: str
    cluster_id: int
    server_aliases: List[str]
    destination_url: AnyUrl
    status_code: StatusCodeEnum
    keep_query_parameters: bool
    keep_path: bool
    description: Optional[
        constr(pattern=r"^[a-zA-Z0-9-_ ]+$", min_length=1, max_length=255)
    ]
    deployment_status: DeploymentStatusEnum
    includes: UrlRedirectIncludes


class VirtualHostCreateRequest(BaseCoreApiModel):
    server_software_name: Optional[VirtualHostServerSoftwareNameEnum]
    allow_override_directives: Optional[List[AllowOverrideDirectiveEnum]] = None
    allow_override_option_directives: Optional[
        List[AllowOverrideOptionDirectiveEnum]
    ] = None
    domain: str
    unix_user_id: int
    server_aliases: List[str] = Field(
        [],
    )
    document_root: str | None = None
    fpm_pool_id: Optional[int] = None
    passenger_app_id: Optional[int] = None
    custom_config: Optional[
        constr(pattern=r"^[ -~\n]+$", min_length=1, max_length=65535)
    ] = None


class BorgRepositoryIncludes(BaseCoreApiModel):
    unix_user: Optional[UnixUserResource]
    database: Optional[DatabaseResource]
    cluster: Optional[ClusterResource]


class BorgRepositoryResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    name: constr(pattern=r"^[a-z0-9-_]+$", min_length=1, max_length=64)
    cluster_id: int
    keep_hourly: Optional[int]
    keep_daily: Optional[int]
    keep_weekly: Optional[int]
    keep_monthly: Optional[int]
    keep_yearly: Optional[int]
    unix_user_id: Optional[int]
    database_id: Optional[int]
    unix_id: int
    frequency: str
    deployment_status: DeploymentStatusEnum
    includes: BorgRepositoryIncludes


class CertificateIncludes(BaseCoreApiModel):
    cluster: Optional[ClusterResource]


class CertificateResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    main_common_name: str
    common_names: List[str] = Field(
        ...,
        min_length=1,
    )
    expires_at: datetime
    certificate: constr(
        pattern=r"^[a-zA-Z0-9-_\+\/=\n\\ ]+$", min_length=1, max_length=65535
    )
    ca_chain: constr(
        pattern=r"^[a-zA-Z0-9-_\+\/=\n\\ ]+$", min_length=1, max_length=65535
    )
    private_key: constr(
        pattern=r"^[a-zA-Z0-9-_\+\/=\n\\ ]+$", min_length=1, max_length=65535
    )
    deployment_status: DeploymentStatusEnum
    cluster_id: int
    includes: CertificateIncludes


class CronIncludes(BaseCoreApiModel):
    cluster: Optional[ClusterResource]
    unix_user: Optional[UnixUserResource]
    node: Optional[NodeResource]


class CronResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    cluster_id: int
    node_id: int
    name: constr(pattern=r"^[a-z0-9-_]+$", min_length=1, max_length=64)
    unix_user_id: int
    command: constr(pattern=r"^[!-~](?:[ -~]*[!-~])?$", min_length=1, max_length=65535)
    email_address: Optional[EmailStr]
    schedule: str
    error_count: int
    random_delay_max_seconds: int
    timeout_seconds: Optional[int]
    locking_enabled: bool
    is_active: bool
    memory_limit: Optional[conint(ge=256)]
    cpu_limit: Optional[int]
    deployment_status: DeploymentStatusEnum
    includes: CronIncludes


class DaemonIncludes(BaseCoreApiModel):
    unix_user: Optional[UnixUserResource]
    cluster: Optional[ClusterResource]


class DaemonResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    cluster_id: int
    name: constr(pattern=r"^[a-z0-9-_]+$", min_length=1, max_length=64)
    unix_user_id: int
    command: constr(pattern=r"^[!-~](?:[ -~]*[!-~])?$", min_length=1, max_length=65535)
    nodes_ids: List[int]
    memory_limit: Optional[conint(ge=256)]
    cpu_limit: Optional[int]
    deployment_status: DeploymentStatusEnum
    includes: DaemonIncludes


class DatabaseUserGrantIncludes(BaseCoreApiModel):
    cluster: Optional[ClusterResource]
    database: Optional[DatabaseResource]
    database_user: Optional[DatabaseUserResource]


class DatabaseUserGrantResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    cluster_id: int
    database_id: int
    database_user_id: int
    table_name: Optional[
        constr(pattern=r"^[a-zA-Z0-9-_]+$", min_length=1, max_length=64)
    ]
    privilege_name: MariadbPrivilegeEnum
    deployment_status: DeploymentStatusEnum
    includes: DatabaseUserGrantIncludes


class FpmPoolIncludes(BaseCoreApiModel):
    unix_user: Optional[UnixUserResource]
    cluster: Optional[ClusterResource]


class FpmPoolResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    cluster_id: int
    name: constr(pattern=r"^[a-z0-9-_]+$", min_length=1, max_length=64)
    version: constr(pattern=r"^[0-9]{1,2}\.[0-9]{1,2}$", min_length=3, max_length=4)
    unix_user_id: int
    max_children: int
    max_requests: int
    process_idle_timeout: int
    cpu_limit: Optional[int]
    log_slow_requests_threshold: Optional[int]
    is_namespaced: bool
    memory_limit: Optional[conint(ge=256)]
    php_settings: FpmPoolPhpSettings
    deployment_status: DeploymentStatusEnum
    includes: FpmPoolIncludes


class FtpUserIncludes(BaseCoreApiModel):
    unix_user: Optional[UnixUserResource]
    cluster: Optional[ClusterResource]


class FtpUserResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    cluster_id: int
    username: constr(pattern=r"^[a-z0-9-_.@]+$", min_length=1, max_length=32)
    unix_user_id: int
    directory_path: str
    deployment_status: DeploymentStatusEnum
    includes: FtpUserIncludes


class FirewallRuleIncludes(BaseCoreApiModel):
    node: Optional[NodeResource]
    firewall_group: Optional[FirewallGroupResource]
    haproxy_listen: Optional[HaproxyListenResource]
    cluster: Optional[ClusterResource]


class FirewallRuleResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    cluster_id: int
    node_id: int
    firewall_group_id: Optional[int]
    external_provider_name: Optional[FirewallRuleExternalProviderNameEnum]
    service_name: Optional[FirewallRuleServiceNameEnum]
    haproxy_listen_id: Optional[int]
    port: Optional[int]
    deployment_status: DeploymentStatusEnum
    includes: FirewallRuleIncludes


class HaproxyListenToNodeIncludes(BaseCoreApiModel):
    haproxy_listen: Optional[HaproxyListenResource]
    node: Optional[NodeResource]
    cluster: Optional[ClusterResource]


class HaproxyListenToNodeResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    cluster_id: int
    haproxy_listen_id: int
    node_id: int
    deployment_status: DeploymentStatusEnum
    includes: HaproxyListenToNodeIncludes


class HostsEntryIncludes(BaseCoreApiModel):
    node: Optional[NodeResource]
    cluster: Optional[ClusterResource]


class HostsEntryResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    node_id: int
    host_name: str
    deployment_status: DeploymentStatusEnum
    cluster_id: int
    includes: HostsEntryIncludes


class HtpasswdFileIncludes(BaseCoreApiModel):
    unix_user: Optional[UnixUserResource]
    cluster: Optional[ClusterResource]


class HtpasswdFileResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    cluster_id: int
    unix_user_id: int
    deployment_status: DeploymentStatusEnum
    includes: HtpasswdFileIncludes


class HtpasswdUserIncludes(BaseCoreApiModel):
    htpasswd_file: Optional[HtpasswdFileResource]
    cluster: Optional[ClusterResource]


class HtpasswdUserResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    cluster_id: int
    username: constr(pattern=r"^[a-z0-9-_]+$", min_length=1, max_length=255)
    htpasswd_file_id: int
    deployment_status: DeploymentStatusEnum
    includes: HtpasswdUserIncludes


class MailDomainIncludes(BaseCoreApiModel):
    unix_user: Optional[UnixUserResource]
    cluster: Optional[ClusterResource]


class MailDomainResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    cluster_id: int
    domain: str
    unix_user_id: int
    catch_all_forward_email_addresses: List[EmailStr]
    is_local: bool
    deployment_status: DeploymentStatusEnum
    includes: MailDomainIncludes


class MailHostnameIncludes(BaseCoreApiModel):
    certificate: Optional[CertificateResource]
    cluster: Optional[ClusterResource]


class MailHostnameResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    domain: str
    cluster_id: int
    certificate_id: int
    deployment_status: DeploymentStatusEnum
    includes: MailHostnameIncludes


class MalwareIncludes(BaseCoreApiModel):
    unix_user: Optional[UnixUserResource]
    cluster: Optional[ClusterResource]


class MalwareResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    cluster_id: int
    unix_user_id: int
    name: constr(pattern=r"^[ -~]+$", min_length=1, max_length=255)
    path: str
    last_seen_at: datetime
    includes: MalwareIncludes


class NodeAddOnIncludes(BaseCoreApiModel):
    node: Optional[NodeResource]
    cluster: Optional[ClusterResource]


class NodeAddOnResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    cluster_id: int
    node_id: int
    product: constr(pattern=r"^[a-zA-Z0-9 ]+$", min_length=1, max_length=64)
    quantity: int
    creation_status: CreationStatusEnum
    is_ready: bool
    create_task_collection_uuid: Optional[UUID4]
    includes: NodeAddOnIncludes


class NodeCreateRequest(BaseCoreApiModel):
    product: constr(pattern=r"^[a-zA-Z0-9 ]+$", min_length=1, max_length=64)
    cluster_id: int
    groups: List[NodeGroupEnum]
    comment: Optional[
        constr(pattern=r"^[a-zA-Z0-9-_ ]+$", min_length=1, max_length=255)
    ] = None
    load_balancer_health_checks_groups_pairs: Dict[NodeGroupEnum, List[NodeGroupEnum]]


class NodeCronDependency(BaseCoreApiModel):
    is_dependency: bool
    impact: Optional[str]
    reason: str
    cron: CronResource


class NodeDaemonDependency(BaseCoreApiModel):
    is_dependency: bool
    impact: Optional[str]
    reason: str
    daemon: DaemonResource


class NodeHostsEntryDependency(BaseCoreApiModel):
    is_dependency: bool
    impact: Optional[str]
    reason: str
    hosts_entry: HostsEntryResource


class PassengerAppIncludes(BaseCoreApiModel):
    unix_user: Optional[UnixUserResource]
    cluster: Optional[ClusterResource]


class PassengerAppResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    cluster_id: int
    port: int
    app_type: PassengerAppTypeEnum
    name: constr(pattern=r"^[a-z0-9-_]+$", min_length=1, max_length=64)
    app_root: str
    unix_user_id: int
    environment: PassengerEnvironmentEnum
    environment_variables: Dict[
        constr(pattern=r"^[A-Za-z_]+$"), constr(pattern=r"^[ -~]+$")
    ]
    max_pool_size: int
    max_requests: int
    pool_idle_time: int
    is_namespaced: bool
    cpu_limit: Optional[int]
    includes: PassengerAppIncludes
    nodejs_version: Optional[constr(pattern=r"^[0-9]{1,2}\.[0-9]{1,2}$")]
    deployment_status: DeploymentStatusEnum
    startup_file: Optional[str]


class SshKeyIncludes(BaseCoreApiModel):
    unix_user: Optional[UnixUserResource]
    cluster: Optional[ClusterResource]


class SshKeyResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    cluster_id: int
    public_key: Optional[str]
    private_key: Optional[str]
    identity_file_path: Optional[str]
    name: constr(pattern=r"^[a-zA-Z0-9-_]+$", min_length=1, max_length=128)
    unix_user_id: int
    deployment_status: DeploymentStatusEnum
    includes: SshKeyIncludes


class VirtualHostIncludes(BaseCoreApiModel):
    cluster: Optional[ClusterResource]
    unix_user: Optional[UnixUserResource]
    fpm_pool: Optional[FpmPoolResource]
    passenger_app: Optional[PassengerAppResource]


class VirtualHostResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    unix_user_id: int
    server_software_name: VirtualHostServerSoftwareNameEnum
    allow_override_directives: Optional[List[AllowOverrideDirectiveEnum]]
    allow_override_option_directives: Optional[List[AllowOverrideOptionDirectiveEnum]]
    cluster_id: int
    domain: str
    server_aliases: List[str]
    document_root: str
    fpm_pool_id: Optional[int]
    passenger_app_id: Optional[int]
    custom_config: Optional[
        constr(pattern=r"^[ -~\n]+$", min_length=1, max_length=65535)
    ]
    deployment_status: DeploymentStatusEnum
    includes: VirtualHostIncludes


class BasicAuthenticationRealmIncludes(BaseCoreApiModel):
    htpasswd_file: Optional[HtpasswdFileResource]
    virtual_host: Optional[VirtualHostResource]
    cluster: Optional[ClusterResource]


class BasicAuthenticationRealmResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    cluster_id: int
    directory_path: Optional[str]
    uri_path: Optional[str]
    virtual_host_id: int
    name: constr(pattern=r"^[a-zA-Z0-9-_ ]+$", min_length=1, max_length=64)
    htpasswd_file_id: int
    deployment_status: DeploymentStatusEnum
    includes: BasicAuthenticationRealmIncludes


class BorgArchiveIncludes(BaseCoreApiModel):
    borg_repository: Optional[BorgRepositoryResource]
    cluster: Optional[ClusterResource]


class BorgArchiveResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    cluster_id: int
    borg_repository_id: int
    name: constr(pattern=r"^[a-zA-Z0-9-_]+$", min_length=1, max_length=64)
    is_manually_created: bool
    creation_status: CreationStatusEnum
    is_ready: bool
    create_task_collection_uuid: Optional[UUID4]
    includes: BorgArchiveIncludes


class CmsIncludes(BaseCoreApiModel):
    virtual_host: Optional[VirtualHostResource]
    cluster: Optional[ClusterResource]


class CmsResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    cluster_id: int
    software_name: CmsSoftwareNameEnum
    is_manually_created: bool
    creation_status: CreationStatusEnum
    is_ready: bool
    install_task_collection_uuid: Optional[UUID4]
    version: Optional[constr(pattern=r"^[0-9.]+$", min_length=1, max_length=20)]
    version_updated_at: Optional[datetime]
    virtual_host_id: int
    includes: CmsIncludes


class CertificateManagerIncludes(BaseCoreApiModel):
    certificate: Optional[CertificateResource]
    cluster: Optional[ClusterResource]


class CertificateManagerResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    main_common_name: str
    certificate_id: Optional[int]
    last_request_task_collection_uuid: Optional[UUID4]
    common_names: List[str] = Field(
        ...,
        min_length=1,
    )
    provider_name: CertificateProviderNameEnum
    cluster_id: int
    request_callback_url: Optional[AnyUrl]
    includes: CertificateManagerIncludes


class MailAccountIncludes(BaseCoreApiModel):
    mail_domain: Optional[MailDomainResource]
    cluster: Optional[ClusterResource]


class MailAccountResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    local_part: constr(pattern=r"^[a-z0-9-.]+$", min_length=1, max_length=64)
    mail_domain_id: int
    cluster_id: int
    quota: Optional[int]
    deployment_status: DeploymentStatusEnum
    includes: MailAccountIncludes


class MailAliasIncludes(BaseCoreApiModel):
    mail_domain: Optional[MailDomainResource]
    cluster: Optional[ClusterResource]


class MailAliasResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    cluster_id: int
    local_part: constr(pattern=r"^[a-z0-9-.]+$", min_length=1, max_length=64)
    mail_domain_id: int
    forward_email_addresses: List[EmailStr] = Field(
        ...,
        min_length=1,
    )
    deployment_status: DeploymentStatusEnum
    includes: MailAliasIncludes


class DaemonLogResource(BaseCoreApiModel):
    application_name: constr(min_length=1, max_length=65535)
    priority: int
    pid: int
    message: constr(min_length=1, max_length=65535)
    node_hostname: str
    timestamp: datetime


class NodeSpecificationsResource(BaseCoreApiModel):
    hostname: str
    memory_mib: int
    cpu_cores: int
    disk_gib: int
    usable_cpu_cores: int
    usable_memory_mib: int
    usable_disk_gib: int


class RequestLogIncludes(BaseCoreApiModel):
    pass


class RequestLogResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    ip_address: str
    path: str
    method: HTTPMethod
    query_parameters: Dict[str, str]
    body: Any
    api_user_id: int
    request_id: UUID4
    correlation_id: UUID4
    includes: RequestLogIncludes


class ObjectLogIncludes(BaseCoreApiModel):
    pass


class ObjectLogResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    object_id: int
    object_model_name: Optional[
        constr(pattern=r"^[a-zA-Z0-9]+$", min_length=1, max_length=255)
    ]
    request_id: Optional[UUID4]
    type: ObjectLogTypeEnum
    causer_type: Optional[CauserTypeEnum]
    causer_id: Optional[int]
    customer_id: Optional[int]
    changes: dict[str, tuple[Any, Any]] | None
    includes: ObjectLogIncludes


class SimpleSpecificationsResource(RootModelCollectionMixin, RootCoreApiModel):  # type: ignore[misc]
    root: List[str]


class PolicyResultResource(BaseCoreApiModel):
    satisfied: bool
    object_id: Optional[int]
    results: Dict[str, "PolicyResultResource"]


class PolicyResultsResource(BaseCoreApiModel):
    summary: str
    results: Dict[str, PolicyResultResource]


class ConcreteSpecificationSatisfyResult(BaseCoreApiModel):
    satisfied: bool
    requirement: str


class ConcreteSpecificationSatisfyResultResource(BaseCoreApiModel):
    satisfied: bool
    requirement: str


class CompositeSpecificationSatisfyResult(BaseCoreApiModel):
    name: str
    results: List[
        Union[ConcreteSpecificationSatisfyResult, "CompositeSpecificationSatisfyResult"]
    ]
    mode: SpecificationMode


class CompositeSpecificationSatisfyResultResource(BaseCoreApiModel):
    name: str
    satisfied: bool
    results: List[
        Union[
            ConcreteSpecificationSatisfyResultResource,
            "CompositeSpecificationSatisfyResultResource",
        ]
    ]
    mode: SpecificationMode


class ClusterBorgPropertiesCreateRequest(BaseCoreApiModel):
    automatic_borg_repositories_prune_enabled: bool = True


class ClusterBorgPropertiesIncludes(BaseCoreApiModel):
    pass


class ClusterBorgPropertiesResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    automatic_borg_repositories_prune_enabled: bool
    cluster_id: int
    deployment_status: DeploymentStatusEnum
    includes: ClusterBorgPropertiesIncludes


class ClusterBorgPropertiesUpdateRequest(BaseCoreApiModel):
    automatic_borg_repositories_prune_enabled: Optional[bool] = None


class ClusterCmsPropertiesIncludes(BaseCoreApiModel):
    pass


class ClusterCmsPropertiesResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    default_admin_email_address: EmailStr
    cluster_id: int
    deployment_status: DeploymentStatusEnum
    includes: ClusterCmsPropertiesIncludes


class ClusterCmsPropertiesUpdateRequest(BaseCoreApiModel):
    default_admin_email_address: Optional[EmailStr] = None


class ClusterElasticsearchPropertiesCreateRequest(BaseCoreApiModel):
    elasticsearch_default_users_password: constr(
        pattern=r"^[a-zA-Z0-9]+$", min_length=24, max_length=255
    )
    kibana_domain: str


class ClusterElasticsearchPropertiesIncludes(BaseCoreApiModel):
    pass


class ClusterElasticsearchPropertiesResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    elasticsearch_default_users_password: constr(
        pattern=r"^[a-zA-Z0-9]+$", min_length=24, max_length=255
    )
    kibana_domain: str
    cluster_id: int
    deployment_status: DeploymentStatusEnum
    includes: ClusterElasticsearchPropertiesIncludes


class ClusterElasticsearchPropertiesUpdateRequest(BaseCoreApiModel):
    elasticsearch_default_users_password: Optional[
        constr(pattern=r"^[a-zA-Z0-9]+$", min_length=24, max_length=255)
    ] = None
    kibana_domain: Optional[str] = None


class ClusterFirewallPropertiesCreateRequest(BaseCoreApiModel):
    firewall_rules_external_providers_enabled: bool = False


class ClusterFirewallPropertiesIncludes(BaseCoreApiModel):
    pass


class ClusterFirewallPropertiesResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    firewall_rules_external_providers_enabled: bool
    cluster_id: int
    deployment_status: DeploymentStatusEnum
    includes: ClusterFirewallPropertiesIncludes


class ClusterFirewallPropertiesUpdateRequest(BaseCoreApiModel):
    firewall_rules_external_providers_enabled: Optional[bool] = None


class ClusterGrafanaPropertiesCreateRequest(BaseCoreApiModel):
    grafana_domain: str


class ClusterGrafanaPropertiesIncludes(BaseCoreApiModel):
    pass


class ClusterGrafanaPropertiesResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    grafana_domain: str
    cluster_id: int
    deployment_status: DeploymentStatusEnum
    includes: ClusterGrafanaPropertiesIncludes


class ClusterGrafanaPropertiesUpdateRequest(BaseCoreApiModel):
    grafana_domain: Optional[str] = None


class HealthCheckProfileEnum(StrEnum):
    DEFAULT = "default"
    STRICT = "strict"


class ClusterHealthCheckPropertiesIncludes(BaseCoreApiModel):
    pass


class ClusterHealthCheckPropertiesResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    profile: HealthCheckProfileEnum
    cluster_id: int
    deployment_status: DeploymentStatusEnum
    includes: ClusterHealthCheckPropertiesIncludes


class ClusterHealthCheckPropertiesUpdateRequest(BaseCoreApiModel):
    profile: Optional[HealthCheckProfileEnum] = None


class ClusterKernelcarePropertiesCreateRequest(BaseCoreApiModel):
    kernelcare_license_key: constr(
        pattern=r"^[a-zA-Z0-9]+$", min_length=16, max_length=16
    )


class ClusterKernelcarePropertiesIncludes(BaseCoreApiModel):
    pass


class ClusterKernelcarePropertiesResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    kernelcare_license_key: constr(
        pattern=r"^[a-zA-Z0-9]+$", min_length=16, max_length=16
    )
    cluster_id: int
    deployment_status: DeploymentStatusEnum
    includes: ClusterKernelcarePropertiesIncludes


class ClusterKernelcarePropertiesUpdateRequest(BaseCoreApiModel):
    kernelcare_license_key: Optional[
        constr(pattern=r"^[a-zA-Z0-9]+$", min_length=16, max_length=16)
    ] = None


class ClusterLoadBalancingPropertiesIncludes(BaseCoreApiModel):
    pass


class ClusterMaintenancePropertiesIncludes(BaseCoreApiModel):
    pass


class ClusterMaintenancePropertiesResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    periodic_standard_update_day_of_month: int
    periodic_standard_update_time_of_day: time
    cluster_id: int
    deployment_status: DeploymentStatusEnum
    includes: ClusterMaintenancePropertiesIncludes


class ClusterMaintenancePropertiesUpdateRequest(BaseCoreApiModel):
    periodic_standard_update_day_of_month: Optional[int] = None
    periodic_standard_update_time_of_day: Optional[time] = None


class ClusterMariadbPropertiesCreateRequest(BaseCoreApiModel):
    mariadb_version: Literal["11.8"] = "11.8"
    mariadb_backup_interval: conint(ge=1, le=24) = 24
    mariadb_backup_local_retention: conint(ge=1, le=24) = 3


class ClusterMariadbPropertiesIncludes(BaseCoreApiModel):
    pass


class ClusterMariadbPropertiesResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    mariadb_version: constr(pattern=r"^[0-9]{1,2}\.[0-9]{1,2}$")
    mariadb_backup_interval: conint(ge=1, le=24)
    mariadb_backup_local_retention: conint(ge=1, le=24)
    cluster_id: int
    deployment_status: DeploymentStatusEnum
    includes: ClusterMariadbPropertiesIncludes


class ClusterMariadbPropertiesUpdateRequest(BaseCoreApiModel):
    mariadb_backup_interval: Optional[conint(ge=1, le=24)] = None
    mariadb_backup_local_retention: Optional[conint(ge=1, le=24)] = None


class ClusterMeilisearchPropertiesIncludes(BaseCoreApiModel):
    pass


class ClusterMetabasePropertiesCreateRequest(BaseCoreApiModel):
    metabase_domain: str


class ClusterMetabasePropertiesIncludes(BaseCoreApiModel):
    pass


class ClusterMetabasePropertiesResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    metabase_domain: str
    cluster_id: int
    deployment_status: DeploymentStatusEnum
    includes: ClusterMetabasePropertiesIncludes


class ClusterMetabasePropertiesUpdateRequest(BaseCoreApiModel):
    metabase_domain: Optional[str] = None


class ClusterNewRelicPropertiesCreateRequest(BaseCoreApiModel):
    new_relic_apm_license_key: Optional[
        constr(pattern=r"^[a-zA-Z0-9]+$", min_length=40, max_length=40)
    ] = None
    new_relic_infrastructure_license_key: Optional[
        constr(pattern=r"^[a-zA-Z0-9]+$", min_length=40, max_length=40)
    ] = None


class ClusterNewRelicPropertiesIncludes(BaseCoreApiModel):
    pass


class ClusterNewRelicPropertiesResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    new_relic_apm_license_key: Optional[
        constr(pattern=r"^[a-zA-Z0-9]+$", min_length=40, max_length=40)
    ]
    new_relic_infrastructure_license_key: Optional[
        constr(pattern=r"^[a-zA-Z0-9]+$", min_length=40, max_length=40)
    ]
    cluster_id: int
    deployment_status: DeploymentStatusEnum
    includes: ClusterNewRelicPropertiesIncludes


class ClusterNewRelicPropertiesUpdateRequest(BaseCoreApiModel):
    new_relic_apm_license_key: Optional[
        constr(pattern=r"^[a-zA-Z0-9]+$", min_length=40, max_length=40)
    ] = None
    new_relic_infrastructure_license_key: Optional[
        constr(pattern=r"^[a-zA-Z0-9]+$", min_length=40, max_length=40)
    ] = None


class ClusterNodejsPropertiesCreateRequest(BaseCoreApiModel):
    nodejs_versions: List[str]


class ClusterNodejsPropertiesIncludes(BaseCoreApiModel):
    pass


class ClusterNodejsPropertiesResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    nodejs_versions: List[NodejsVersion]
    cluster_id: int
    deployment_status: DeploymentStatusEnum
    includes: ClusterNodejsPropertiesIncludes


class ClusterNodejsPropertiesUpdateRequest(BaseCoreApiModel):
    nodejs_versions: Optional[List[str]] = None


class ClusterOsPropertiesCreateRequest(BaseCoreApiModel):
    automatic_upgrades_enabled: bool = False


class ClusterOsPropertiesIncludes(BaseCoreApiModel):
    pass


class ClusterOsPropertiesResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    automatic_upgrades_enabled: bool
    cluster_id: int
    deployment_status: DeploymentStatusEnum
    includes: ClusterOsPropertiesIncludes


class ClusterOsPropertiesUpdateRequest(BaseCoreApiModel):
    automatic_upgrades_enabled: Optional[bool] = None


class ClusterPhpPropertiesIncludes(BaseCoreApiModel):
    pass


class ClusterPostgresqlPropertiesCreateRequest(BaseCoreApiModel):
    postgresql_version: int = 15
    postgresql_backup_local_retention: conint(ge=1, le=24) = 3
    postgresql_backup_interval: conint(ge=1, le=24) = 24


class ClusterPostgresqlPropertiesIncludes(BaseCoreApiModel):
    pass


class ClusterPostgresqlPropertiesResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    postgresql_version: int
    postgresql_backup_local_retention: conint(ge=1, le=24)
    postgresql_backup_interval: conint(ge=1, le=24)
    cluster_id: int
    deployment_status: DeploymentStatusEnum
    includes: ClusterPostgresqlPropertiesIncludes


class ClusterPostgresqlPropertiesUpdateRequest(BaseCoreApiModel):
    postgresql_backup_local_retention: Optional[conint(ge=1, le=24)] = None
    postgresql_backup_interval: Optional[conint(ge=1, le=24)] = None


class ClusterRabbitmqPropertiesCreateRequest(BaseCoreApiModel):
    rabbitmq_admin_password: constr(
        pattern=r"^[a-zA-Z0-9]+$", min_length=24, max_length=255
    )
    rabbitmq_management_domain: str


class ClusterRabbitmqPropertiesIncludes(BaseCoreApiModel):
    pass


class ClusterRabbitmqPropertiesResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    rabbitmq_admin_password: constr(
        pattern=r"^[a-zA-Z0-9]+$", min_length=24, max_length=255
    )
    rabbitmq_management_domain: str
    cluster_id: int
    deployment_status: DeploymentStatusEnum
    includes: ClusterRabbitmqPropertiesIncludes


class ClusterRabbitmqPropertiesUpdateRequest(BaseCoreApiModel):
    rabbitmq_admin_password: Optional[
        constr(pattern=r"^[a-zA-Z0-9]+$", min_length=24, max_length=255)
    ] = None
    rabbitmq_management_domain: Optional[str] = None


class ClusterRedisPropertiesCreateRequest(BaseCoreApiModel):
    redis_password: constr(pattern=r"^[a-zA-Z0-9]+$", min_length=24, max_length=255)
    redis_memory_limit: int


class ClusterRedisPropertiesIncludes(BaseCoreApiModel):
    pass


class ClusterRedisPropertiesResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    redis_password: constr(pattern=r"^[a-zA-Z0-9]+$", min_length=24, max_length=255)
    redis_memory_limit: int
    cluster_id: int
    deployment_status: DeploymentStatusEnum
    includes: ClusterRedisPropertiesIncludes


class ClusterRedisPropertiesUpdateRequest(BaseCoreApiModel):
    redis_password: Optional[
        constr(pattern=r"^[a-zA-Z0-9]+$", min_length=24, max_length=255)
    ] = None
    redis_memory_limit: Optional[int] = None


class ClusterSinglestorePropertiesCreateRequest(BaseCoreApiModel):
    singlestore_studio_domain: str
    singlestore_api_domain: str
    singlestore_license_key: constr(pattern=r"^[ -~]+$", min_length=144, max_length=144)
    singlestore_root_password: constr(
        pattern=r"^[a-zA-Z0-9]+$", min_length=24, max_length=255
    )


class ClusterSinglestorePropertiesIncludes(BaseCoreApiModel):
    pass


class ClusterSinglestorePropertiesResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    singlestore_studio_domain: str
    singlestore_api_domain: str
    singlestore_license_key: constr(
        pattern=r"^[ -~]+$", min_length=144, max_length=6144
    )
    singlestore_root_password: constr(
        pattern=r"^[a-zA-Z0-9]+$", min_length=24, max_length=255
    )
    cluster_id: int
    deployment_status: DeploymentStatusEnum
    includes: ClusterSinglestorePropertiesIncludes


class ClusterSinglestorePropertiesUpdateRequest(BaseCoreApiModel):
    singlestore_studio_domain: Optional[str] = None
    singlestore_api_domain: Optional[str] = None
    singlestore_license_key: Optional[
        constr(pattern=r"^[ -~]+$", min_length=144, max_length=144)
    ] = None
    singlestore_root_password: Optional[
        constr(pattern=r"^[a-zA-Z0-9]+$", min_length=24, max_length=255)
    ] = None


class ClusterUnixUsersPropertiesIncludes(BaseCoreApiModel):
    pass


class ClusterLoadBalancingPropertiesResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    http_retry_properties: HttpRetryProperties
    load_balancing_method: LoadBalancingMethodEnum
    cluster_id: int
    deployment_status: DeploymentStatusEnum
    includes: ClusterLoadBalancingPropertiesIncludes


class ClusterLoadBalancingPropertiesUpdateRequest(BaseCoreApiModel):
    http_retry_properties: Optional[HttpRetryProperties] = None
    load_balancing_method: Optional[LoadBalancingMethodEnum] = None


class ClusterMeilisearchPropertiesCreateRequest(BaseCoreApiModel):
    meilisearch_backup_local_retention: conint(ge=1, le=24) = 3
    meilisearch_master_key: constr(
        pattern=r"^[a-zA-Z0-9]+$", min_length=16, max_length=24
    )
    meilisearch_environment: MeilisearchEnvironmentEnum
    meilisearch_backup_interval: conint(ge=1, le=24) = 24


class ClusterMeilisearchPropertiesResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    meilisearch_backup_local_retention: conint(ge=1, le=24)
    meilisearch_master_key: constr(
        pattern=r"^[a-zA-Z0-9]+$", min_length=16, max_length=24
    )
    meilisearch_environment: MeilisearchEnvironmentEnum
    meilisearch_backup_interval: conint(ge=1, le=24)
    cluster_id: int
    deployment_status: DeploymentStatusEnum
    includes: ClusterMeilisearchPropertiesIncludes


class ClusterMeilisearchPropertiesUpdateRequest(BaseCoreApiModel):
    meilisearch_backup_local_retention: Optional[conint(ge=1, le=24)] = None
    meilisearch_master_key: Optional[
        constr(pattern=r"^[a-zA-Z0-9]+$", min_length=16, max_length=24)
    ] = None
    meilisearch_environment: Optional[MeilisearchEnvironmentEnum] = None
    meilisearch_backup_interval: Optional[conint(ge=1, le=24)] = None


class ClusterPhpPropertiesCreateRequest(BaseCoreApiModel):
    php_versions: List[
        constr(pattern=r"^[0-9]{1,2}\.[0-9]{1,2}$", min_length=3, max_length=4)
    ]
    custom_php_modules_names: List[PhpExtensionEnum] = Field(
        [],
    )
    php_settings: PhpSettings
    php_ioncube_enabled: bool = False
    php_sessions_spread_enabled: bool = True


class ClusterPhpPropertiesResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    php_versions: List[
        constr(pattern=r"^[0-9]{1,2}\.[0-9]{1,2}$", min_length=3, max_length=4)
    ]
    custom_php_modules_names: List[PhpExtensionEnum]
    php_settings: PhpSettings
    php_ioncube_enabled: bool
    php_sessions_spread_enabled: bool
    cluster_id: int
    deployment_status: DeploymentStatusEnum
    includes: ClusterPhpPropertiesIncludes


class ClusterPhpPropertiesUpdateRequest(BaseCoreApiModel):
    php_versions: Optional[
        List[constr(pattern=r"^[0-9]{1,2}\.[0-9]{1,2}$", min_length=3, max_length=4)]
    ] = None
    custom_php_modules_names: Optional[List[PhpExtensionEnum]] = None
    php_settings: Optional[PhpSettings] = None
    php_ioncube_enabled: Optional[bool] = None
    php_sessions_spread_enabled: Optional[bool] = None


class ClusterUnixUsersPropertiesResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    unix_users_home_directory: UnixUserHomeDirectoryEnum
    cluster_id: int
    deployment_status: DeploymentStatusEnum
    includes: ClusterUnixUsersPropertiesIncludes


class ClusterWebhookPropertiesIncludes(BaseCoreApiModel):
    pass


class ClusterWebhookPropertiesResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    callback_url: Optional[AnyUrl]
    cluster_id: int
    deployment_status: DeploymentStatusEnum
    includes: ClusterWebhookPropertiesIncludes


class ClusterWebhookPropertiesUpdateRequest(BaseCoreApiModel):
    callback_url: Optional[AnyUrl] = None


class SpecificationModeEnum(StrEnum):
    SINGLE = "Single"
    OR = "Or"
    AND = "And"


class SpecificationNameEnum(StrEnum):
    CLUSTER_SUPPORTS_VIRTUAL_HOSTS = "Cluster supports virtual hosts"
    CLUSTER_SUPPORTS_MARIADB_ENCRYPTION_KEYS = (
        "Cluster supports MariaDB encryption keys"
    )
    CLUSTER_SUPPORTS_MARIADB_DATABASES = "Cluster supports MariaDB databases"
    CLUSTER_SUPPORTS_MARIADB_DATABASE_USERS = "Cluster supports MariaDB database users"
    CLUSTER_SUPPORTS_POSTGRESQL_DATABASES = "Cluster supports PostgreSQL databases"
    CLUSTER_SUPPORTS_POSTGRESQL_DATABASE_USERS = (
        "Cluster supports PostgreSQL database users"
    )
    CLUSTER_SUPPORTS_NGINX_VIRTUAL_HOSTS = "Cluster supports nginx virtual hosts"
    CLUSTER_SUPPORTS_APACHE_VIRTUAL_HOSTS = "Cluster supports Apache virtual hosts"
    CLUSTER_SUPPORTS_NGINX_CUSTOM_CONFIGS = "Cluster supports nginx custom configs"
    CLUSTER_SUPPORTS_NGINX_CUSTOM_CONFIG_SNIPPETS = (
        "Cluster supports nginx custom config snippets"
    )
    CLUSTER_SUPPORTS_APACHE_CUSTOM_CONFIG_SNIPPETS = (
        "Cluster supports Apache custom config snippets"
    )
    CLUSTER_SUPPORTS_URL_REDIRECTS = "Cluster supports URL redirects"
    CLUSTER_SUPPORTS_HTPASSWD_FILES = "Cluster supports htpasswd files"
    CLUSTER_SUPPORTS_MAIL_DOMAINS = "Cluster supports mail domains"
    CLUSTER_SUPPORTS_MAIL_HOSTNAMES = "Cluster supports mail hostnames"
    CLUSTER_SUPPORTS_BORG_REPOSITORIES = "Cluster supports Borg repositories"
    CLUSTER_SUPPORTS_FTP_USERS = "Cluster supports FTP users"
    CLUSTER_SUPPORTS_FPM_POOLS = "Cluster supports FPM pools"
    CLUSTER_SUPPORTS_PASSENGER_APPS = "Cluster supports Passenger apps"
    CLUSTER_SUPPORTS_REDIS_INSTANCES = "Cluster supports Redis instances"
    CLUSTER_SUPPORTS_N8N_INSTANCES = "Cluster supports n8n instances"
    CLUSTER_SUPPORTS_UNIX_USERS = "Cluster supports UNIX users"
    CLUSTER_SUPPORTS_CMSES = "Cluster supports CMSes"
    CLUSTER_SUPPORTS_FIREWALL_RULES = "Cluster supports firewall rules"
    CLUSTER_SUPPORTS_FIREWALL_GROUPS = "Cluster supports firewall groups"
    CLUSTER_SUPPORTS_MALDET_NODES = "Cluster supports maldet nodes"
    CLUSTER_SUPPORTS_DOCKER_NODES = "Cluster supports Docker nodes"
    CLUSTER_SUPPORTS_FFMPEG_NODES = "Cluster supports FFmpeg nodes"
    CLUSTER_SUPPORTS_GHOSTSCRIPT_NODES = "Cluster supports Ghostscript nodes"
    CLUSTER_SUPPORTS_LIBREOFFICE_NODES = "Cluster supports LibreOffice nodes"
    CLUSTER_SUPPORTS_PUPPETEER_NODES = "Cluster supports Puppeteer nodes"
    CLUSTER_SUPPORTS_N8N_NODES = "Cluster supports n8n nodes"
    CLUSTER_SUPPORTS_CLAMAV_NODES = "Cluster supports ClamAV nodes"
    CLUSTER_SUPPORTS_GNU_MAILUTILS_NODES = "Cluster supports GNU Mailutils nodes"
    CLUSTER_SUPPORTS_IMAGEMAGICK_NODES = "Cluster supports ImageMagick nodes"
    CLUSTER_SUPPORTS_HAPROXY_NODES = "Cluster supports HAProxy nodes"
    CLUSTER_SUPPORTS_PROFTPD_NODES = "Cluster supports ProFTPD nodes"
    CLUSTER_SUPPORTS_DOVECOT_NODES = "Cluster supports Dovecot nodes"
    CLUSTER_SUPPORTS_ADMIN_NODES = "Cluster supports admin nodes"
    CLUSTER_SUPPORTS_APACHE_NODES = "Cluster supports Apache nodes"
    CLUSTER_SUPPORTS_NGINX_NODES = "Cluster supports nginx nodes"
    CLUSTER_SUPPORTS_FAST_REDIRECT_NODES = "Cluster supports Fast Redirect nodes"
    CLUSTER_SUPPORTS_MARIADB_NODES = "Cluster supports MariaDB nodes"
    CLUSTER_SUPPORTS_POSTGRESQL_NODES = "Cluster supports PostgreSQL nodes"
    CLUSTER_SUPPORTS_PHP_NODES = "Cluster supports PHP nodes"
    CLUSTER_SUPPORTS_COMPOSER_NODES = "Cluster supports Composer nodes"
    CLUSTER_SUPPORTS_NODEJS_NODES = "Cluster supports NodeJS nodes"
    CLUSTER_SUPPORTS_PASSENGER_NODES = "Cluster supports Passenger nodes"
    CLUSTER_SUPPORTS_KERNELCARE_NODES = "Cluster supports KernelCare nodes"
    CLUSTER_SUPPORTS_NEW_RELIC_NODES = "Cluster supports New Relic nodes"
    CLUSTER_SUPPORTS_REDIS_NODES = "Cluster supports Redis nodes"
    CLUSTER_SUPPORTS_MEILISEARCH_NODES = "Cluster supports Meilisearch nodes"
    CLUSTER_SUPPORTS_GRAFANA_NODES = "Cluster supports Grafana nodes"
    CLUSTER_SUPPORTS_SINGLESTORE_NODES = "Cluster supports SingleStore nodes"
    CLUSTER_SUPPORTS_ELASTICSEARCH_NODES = "Cluster supports Elasticsearch nodes"
    CLUSTER_SUPPORTS_RABBITMQ_NODES = "Cluster supports RabbitMQ nodes"
    CLUSTER_SUPPORTS_METABASE_NODES = "Cluster supports Metabase nodes"
    UNIX_USER_SUPPORTS_VIRTUAL_HOSTS = "UNIX user supports virtual hosts"
    UNIX_USER_SUPPORTS_MAIL_DOMAINS = "UNIX user supports mail domains"
    CLUSTER_SUPPORTS_LOAD_BALANCER_SERVICE_ACCOUNT_SERVICE_ACCOUNT_TO_CLUSTER = (
        "Cluster supports Load Balancer service account service account to cluster"
    )
    CLUSTER_SUPPORTS_DOMAIN_ROUTERS = "Cluster supports domain routers"
    CLUSTER_SUPPORTS_MARIADB_DATABASE_BORG_REPOSITORIES = (
        "Cluster supports MariaDB database Borg repositories"
    )
    CLUSTER_SUPPORTS_UNIX_USER_BORG_REPOSITORIES = (
        "Cluster supports UNIX user Borg repositories"
    )
    CLUSTER_SUPPORTS_PROJECTS = "Cluster supports projects"


class TableInnodbDataLengths(BaseCoreApiModel):
    name: str
    data_length_bytes: int
    index_length_bytes: int
    total_length_bytes: int


class DatabaseInnodbDataLengths(BaseCoreApiModel):
    name: str
    total_length_bytes: int
    tables_data_lengths: List[TableInnodbDataLengths]


class DatabaseInnodbReport(BaseCoreApiModel):
    innodb_buffer_pool_size_bytes: int
    total_innodb_data_length_bytes: int
    databases_innodb_data_lengths: List[DatabaseInnodbDataLengths]


class FpmPoolChildStatus(BaseCoreApiModel):
    current_request_duration: int
    http_method: str
    http_uri: str
    basic_authentication_user: Optional[str]
    script: Optional[str]


class FpmPoolNodeStatus(BaseCoreApiModel):
    node_id: int
    child_statuses: List[FpmPoolChildStatus]
    current_amount_children: conint(ge=0)


class BasicAuthenticationRealmsSearchRequest(BaseCoreApiModel):
    cluster_id: Optional[int] = None
    virtual_host_id: Optional[int] = None
    name: Optional[str] = None
    htpasswd_file_id: Optional[int] = None


class BorgArchivesSearchRequest(BaseCoreApiModel):
    cluster_id: Optional[int] = None
    borg_repository_id: Optional[int] = None
    is_manually_created: Optional[bool] = None
    is_ready: Optional[bool] = None
    creation_status: CreationStatusEnum | None = None
    name: Optional[str] = None


class BorgRepositoriesSearchRequest(BaseCoreApiModel):
    name: Optional[str] = None
    unix_id: Optional[int] = None
    cluster_id: Optional[int] = None
    unix_user_id: Optional[int] = None
    database_id: Optional[int] = None


class CarbonTxtsSearchRequest(BaseCoreApiModel):
    cluster_id: Optional[int] = None


class CertificatesSearchRequest(BaseCoreApiModel):
    main_common_name: Optional[str] = None
    common_names: Optional[str] = None
    cluster_id: Optional[int] = None


class ClustersBorgPropertiesSearchRequest(BaseCoreApiModel):
    automatic_borg_repositories_prune_enabled: Optional[bool] = None
    cluster_id: Optional[int] = None


class ClustersCmsPropertiesSearchRequest(BaseCoreApiModel):
    default_admin_email_address: Optional[EmailStr] = None
    cluster_id: Optional[int] = None


class ClustersElasticsearchPropertiesSearchRequest(BaseCoreApiModel):
    kibana_domain: Optional[str] = None
    cluster_id: Optional[int] = None


class ClustersFirewallPropertiesSearchRequest(BaseCoreApiModel):
    firewall_rules_external_providers_enabled: Optional[bool] = None
    cluster_id: Optional[int] = None


class ClustersGrafanaPropertiesSearchRequest(BaseCoreApiModel):
    grafana_domain: Optional[str] = None
    cluster_id: Optional[int] = None


class ClustersHealthCheckPropertiesSearchRequest(BaseCoreApiModel):
    profile: Optional[HealthCheckProfileEnum] = None
    cluster_id: Optional[int] = None


class ClustersKernelcarePropertiesSearchRequest(BaseCoreApiModel):
    kernelcare_license_key: Optional[str] = None
    cluster_id: Optional[int] = None


class ClustersMaintenancePropertiesSearchRequest(BaseCoreApiModel):
    periodic_standard_update_day_of_month: Optional[int] = None
    cluster_id: Optional[int] = None


class ClustersMariadbPropertiesSearchRequest(BaseCoreApiModel):
    mariadb_version: Optional[str] = None
    mariadb_backup_interval: Optional[int] = None
    mariadb_backup_local_retention: Optional[int] = None
    cluster_id: Optional[int] = None


class ClustersMetabasePropertiesSearchRequest(BaseCoreApiModel):
    metabase_domain: Optional[str] = None
    cluster_id: Optional[int] = None


class ClustersNewRelicPropertiesSearchRequest(BaseCoreApiModel):
    cluster_id: Optional[int] = None


class ClustersNodejsPropertiesSearchRequest(BaseCoreApiModel):
    nodejs_versions: Optional[str] = None
    cluster_id: Optional[int] = None


class ClustersOsPropertiesSearchRequest(BaseCoreApiModel):
    automatic_upgrades_enabled: Optional[bool] = None
    cluster_id: Optional[int] = None


class ClustersPostgresqlPropertiesSearchRequest(BaseCoreApiModel):
    postgresql_version: Optional[int] = None
    postgresql_backup_local_retention: Optional[int] = None
    postgresql_backup_interval: Optional[int] = None
    cluster_id: Optional[int] = None


class ClustersRabbitmqPropertiesSearchRequest(BaseCoreApiModel):
    rabbitmq_management_domain: Optional[str] = None
    cluster_id: Optional[int] = None


class ClustersRedisPropertiesSearchRequest(BaseCoreApiModel):
    redis_memory_limit: Optional[int] = None
    cluster_id: Optional[int] = None


class ClustersSearchRequest(BaseCoreApiModel):
    name: Optional[str] = None
    region_id: Optional[int] = None
    description: Optional[str] = None
    customer_id: Optional[int] = None
    cephfs_enabled: Optional[bool] = None
    nfs_enabled: Optional[bool] = None
    is_ready: Optional[bool] = None
    creation_status: CreationStatusEnum | None = None


class ClustersSinglestorePropertiesSearchRequest(BaseCoreApiModel):
    singlestore_studio_domain: Optional[str] = None
    singlestore_api_domain: Optional[str] = None
    cluster_id: Optional[int] = None


class CmsesSearchRequest(BaseCoreApiModel):
    cluster_id: Optional[int] = None
    software_name: Optional[CmsSoftwareNameEnum] = None
    is_manually_created: Optional[bool] = None
    is_ready: Optional[bool] = None
    creation_status: CreationStatusEnum | None = None
    virtual_host_id: Optional[int] = None


class CronsSearchRequest(BaseCoreApiModel):
    cluster_id: Optional[int] = None
    node_id: Optional[int] = None
    name: Optional[str] = None
    unix_user_id: Optional[int] = None
    email_address: Optional[EmailStr] = None
    locking_enabled: Optional[bool] = None
    is_active: Optional[bool] = None
    command: Optional[str] = None
    schedule: Optional[str] = None


class CustomConfigsSearchRequest(BaseCoreApiModel):
    name: Optional[str] = None
    cluster_id: Optional[int] = None
    server_software_name: Optional[CustomConfigServerSoftwareNameEnum] = None


class CustomersSearchRequest(BaseCoreApiModel):
    identifier: Optional[str] = None
    dns_subdomain: Optional[str] = None
    is_internal: Optional[bool] = None
    team_code: Optional[str] = None


class DaemonsSearchRequest(BaseCoreApiModel):
    cluster_id: Optional[int] = None
    name: Optional[str] = None
    unix_user_id: Optional[int] = None
    nodes_ids: Optional[int] = None


class DatabaseUsersSearchRequest(BaseCoreApiModel):
    phpmyadmin_firewall_group_id: Optional[int] = None
    name: Optional[str] = None
    server_software_name: Optional[DatabaseServerSoftwareNameEnum] = None
    cluster_id: Optional[int] = None


class DatabasesSearchRequest(BaseCoreApiModel):
    name: Optional[str] = None
    server_software_name: Optional[DatabaseServerSoftwareNameEnum] = None
    cluster_id: Optional[int] = None
    optimizing_enabled: Optional[bool] = None
    backups_enabled: Optional[bool] = None


class DomainRoutersSearchRequest(BaseCoreApiModel):
    domain: Optional[str] = None
    virtual_host_id: Optional[int] = None
    url_redirect_id: Optional[int] = None
    n8n_instance_id: Optional[int] = None
    category: Optional[DomainRouterCategoryEnum] = None
    cluster_id: Optional[int] = None
    node_id: Optional[int] = None
    certificate_id: Optional[int] = None
    security_txt_policy_id: Optional[int] = None
    carbon_txt_id: Optional[int] = None
    firewall_group_id: Optional[int] = None
    force_ssl: Optional[bool] = None
    quic_enabled: Optional[bool] = None
    is_standards_scan_enabled: Optional[bool] = None


class FirewallGroupsSearchRequest(BaseCoreApiModel):
    name: Optional[str] = None
    cluster_id: Optional[int] = None
    ip_networks: Optional[str] = None


class FirewallRulesSearchRequest(BaseCoreApiModel):
    cluster_id: Optional[int] = None
    node_id: Optional[int] = None
    firewall_group_id: Optional[int] = None
    external_provider_name: Optional[FirewallRuleExternalProviderNameEnum] = None
    service_name: Optional[FirewallRuleServiceNameEnum] = None
    haproxy_listen_id: Optional[int] = None
    port: Optional[int] = None


class FpmPoolsSearchRequest(BaseCoreApiModel):
    cluster_id: Optional[int] = None
    name: Optional[str] = None
    version: Optional[str] = None
    unix_user_id: Optional[int] = None
    max_children: Optional[int] = None
    is_namespaced: Optional[bool] = None


class FtpUsersSearchRequest(BaseCoreApiModel):
    cluster_id: Optional[int] = None
    username: Optional[str] = None
    unix_user_id: Optional[int] = None


class HaproxyListensToNodesSearchRequest(BaseCoreApiModel):
    cluster_id: Optional[int] = None
    haproxy_listen_id: Optional[int] = None
    node_id: Optional[int] = None


class HostsEntriesSearchRequest(BaseCoreApiModel):
    node_id: Optional[int] = None
    host_name: Optional[str] = None
    cluster_id: Optional[int] = None


class HtpasswdFilesSearchRequest(BaseCoreApiModel):
    cluster_id: Optional[int] = None
    unix_user_id: Optional[int] = None


class HtpasswdUsersSearchRequest(BaseCoreApiModel):
    cluster_id: Optional[int] = None
    username: Optional[str] = None
    htpasswd_file_id: Optional[int] = None


class MailAccountsSearchRequest(BaseCoreApiModel):
    local_part: Optional[str] = None
    mail_domain_id: Optional[int] = None
    cluster_id: Optional[int] = None
    quota: Optional[int] = None


class MailAliasesSearchRequest(BaseCoreApiModel):
    cluster_id: Optional[int] = None
    local_part: Optional[str] = None
    mail_domain_id: Optional[int] = None
    forward_email_address: Optional[EmailStr] = None


class MailDomainsSearchRequest(BaseCoreApiModel):
    cluster_id: Optional[int] = None
    domain: Optional[str] = None
    unix_user_id: Optional[int] = None
    catch_all_forward_email_addresses: Optional[EmailStr] = None
    is_local: Optional[bool] = None


class MailHostnamesSearchRequest(BaseCoreApiModel):
    domain: Optional[str] = None
    cluster_id: Optional[int] = None
    certificate_id: Optional[int] = None


class MalwaresSearchRequest(BaseCoreApiModel):
    cluster_id: Optional[int] = None
    unix_user_id: Optional[int] = None
    name: Optional[str] = None


class MariadbEncryptionKeysSearchRequest(BaseCoreApiModel):
    identifier: Optional[int] = None
    cluster_id: Optional[int] = None


class NodeAddOnsSearchRequest(BaseCoreApiModel):
    cluster_id: Optional[int] = None
    node_id: Optional[int] = None
    product: Optional[str] = None
    quantity: Optional[int] = None
    is_ready: Optional[bool] = None
    creation_status: CreationStatusEnum | None = None


class NodesSearchRequest(BaseCoreApiModel):
    hostname: Optional[str] = None
    product: Optional[str] = None
    cluster_id: Optional[int] = None
    groups: Optional[NodeGroupEnum] = None
    comment: Optional[str] = None
    is_ready: Optional[bool] = None
    creation_status: CreationStatusEnum | None = None


class ObjectLogsSearchRequest(BaseCoreApiModel):
    object_id: Optional[int] = None
    object_model_name: Optional[str] = None
    request_id: Optional[UUID4] = None
    type: Optional[ObjectLogTypeEnum] = None
    causer_type: Optional[CauserTypeEnum] = None
    causer_id: Optional[int] = None
    customer_id: Optional[int] = None


class N8nInstanceIncludes(BaseCoreApiModel):
    cluster: ClusterResource | None


class N8nInstanceResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    domain: str
    name: constr(pattern=r"^[a-z0-9-_]+$", min_length=1, max_length=64)
    cluster_id: int
    deployment_status: DeploymentStatusEnum
    includes: N8nInstanceIncludes


class CarbonTxtDisclosureDocTypeEnum(StrEnum):
    WEB_PAGE = "web-page"
    ANNUAL_REPORT = "annual-report"
    SUSTAINABILITY_PAGE = "sustainability-page"
    CERTIFICATE = "certificate"
    CSRD_REPORT = "csrd-report"
    AI_MODEL_CARD = "ai-model-card"
    OTHER = "other"


class CarbonTxtDisclosure(BaseCoreApiModel):
    doc_type: CarbonTxtDisclosureDocTypeEnum
    url: AnyUrl
    valid_until: Optional[datetime] = None
    title: Optional[constr(min_length=1, max_length=255)] = None


class CarbonTxtUpstreamService(BaseCoreApiModel):
    domain: constr(min_length=1, max_length=255)
    service_type: Union[str, List[str]]


class CarbonTxtCreateRequest(BaseCoreApiModel):
    cluster_id: int
    name: constr(pattern=r"^[a-zA-Z0-9-_ ]+$", min_length=1, max_length=32)
    is_default: bool
    disclosures: List[CarbonTxtDisclosure] = Field(
        [],
    )
    upstream_services: List[CarbonTxtUpstreamService] = Field(
        [],
    )


class CarbonTxtUpdateRequest(BaseCoreApiModel):
    name: Optional[
        constr(pattern=r"^[a-zA-Z0-9-_ ]+$", min_length=1, max_length=32)
    ] = None
    disclosures: Optional[List[CarbonTxtDisclosure]] = None
    upstream_services: Optional[List[CarbonTxtUpstreamService]] = None
    is_default: Optional[bool] = None


class CarbonTxtIncludes(BaseCoreApiModel):
    cluster: Optional[ClusterResource]


class CarbonTxtResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    cluster_id: int
    name: constr(pattern=r"^[a-zA-Z0-9-_ ]+$", min_length=1, max_length=32)
    disclosures: List[CarbonTxtDisclosure]
    upstream_services: List[CarbonTxtUpstreamService]
    is_default: bool
    deployment_status: DeploymentStatusEnum
    includes: CarbonTxtIncludes


class DomainRouterIncludes(BaseCoreApiModel):
    virtual_host: Optional[VirtualHostResource]
    url_redirect: Optional[UrlRedirectResource]
    node: Optional[NodeResource]
    certificate: Optional[CertificateResource]
    security_txt_policy: Optional[SecurityTxtPolicyResource]
    carbon_txt: Optional[CarbonTxtResource]
    n8n_instance: Optional[N8nInstanceResource]
    cluster: Optional[ClusterResource]


class DomainRouterResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    domain: str
    virtual_host_id: Optional[int]
    url_redirect_id: Optional[int]
    n8n_instance_id: Optional[int]
    category: DomainRouterCategoryEnum
    cluster_id: int
    node_id: Optional[int]
    certificate_id: Optional[int]
    security_txt_policy_id: Optional[int]
    carbon_txt_id: Optional[int]
    firewall_groups_ids: Optional[List[int]]
    force_ssl: bool
    quic_enabled: bool
    is_standards_scan_enabled: bool
    deployment_status: DeploymentStatusEnum
    includes: DomainRouterIncludes


class NodeDomainRouterDependency(BaseCoreApiModel):
    is_dependency: bool
    impact: Optional[str]
    reason: str
    domain_router: DomainRouterResource


class NodeDependenciesResource(BaseCoreApiModel):
    hostname: str
    groups: List[NodeGroupDependency]
    domain_routers: List[NodeDomainRouterDependency]
    daemons: List[NodeDaemonDependency]
    crons: List[NodeCronDependency]
    hosts_entries: List[NodeHostsEntryDependency]


class RedisInstancesSearchRequest(BaseCoreApiModel):
    port: Optional[int] = None
    name: Optional[str] = None
    cluster_id: Optional[int] = None
    eviction_policy: Optional[RedisEvictionPolicyEnum] = None


class RegionsSearchRequest(BaseCoreApiModel):
    name: Optional[str] = None
    timezone: Optional[str] = None
    iso_3166_alpha_2_country_code: Iso3166Alpha2CountryCodeEnum | None = None


class RequestLogsSearchRequest(BaseCoreApiModel):
    ip_address: Optional[str] = None
    path: Optional[str] = None
    method: Optional[HTTPMethod] = None
    api_user_id: Optional[int] = None
    request_id: Optional[UUID4] = None
    correlation_id: Optional[UUID4] = None


class RootSshKeysSearchRequest(BaseCoreApiModel):
    cluster_id: Optional[int] = None
    name: Optional[str] = None


class SecurityTxtPoliciesSearchRequest(BaseCoreApiModel):
    cluster_id: Optional[int] = None
    email_contacts: Optional[EmailStr] = None
    url_contacts: Optional[AnyUrl] = None
    encryption_key_urls: Optional[AnyUrl] = None
    acknowledgment_urls: Optional[AnyUrl] = None
    policy_urls: Optional[AnyUrl] = None
    opening_urls: Optional[AnyUrl] = None
    preferred_languages: Optional[LanguageCodeEnum] = None


class SshKeysSearchRequest(BaseCoreApiModel):
    cluster_id: Optional[int] = None
    name: Optional[str] = None
    unix_user_id: Optional[int] = None


class UnixUsersSearchRequest(BaseCoreApiModel):
    username: Optional[str] = None
    unix_id: Optional[int] = None
    cluster_id: Optional[int] = None
    shell_name: Optional[ShellNameEnum] = None
    record_usage_files: Optional[bool] = None
    default_php_version: Optional[
        constr(pattern=r"^[0-9]{1,2}\.[0-9]{1,2}$", min_length=3, max_length=4)
    ] = None
    default_nodejs_version: Optional[str] = None
    description: Optional[str] = None


class UrlRedirectsSearchRequest(BaseCoreApiModel):
    domain: Optional[str] = None
    cluster_id: Optional[int] = None
    server_aliases: Optional[str] = None
    destination_url: Optional[AnyUrl] = None
    status_code: Optional[StatusCodeEnum] = None
    keep_query_parameters: Optional[bool] = None
    keep_path: Optional[bool] = None
    description: Optional[str] = None


class VirtualHostsSearchRequest(BaseCoreApiModel):
    unix_user_id: Optional[int] = None
    server_software_name: Optional[VirtualHostServerSoftwareNameEnum] = None
    cluster_id: Optional[int] = None
    domain: Optional[str] = None
    server_aliases: Optional[str] = None
    document_root: Optional[str] = None
    fpm_pool_id: Optional[int] = None
    passenger_app_id: Optional[int] = None


class CertificateManagersSearchRequest(BaseCoreApiModel):
    main_common_name: Optional[str] = None
    certificate_id: Optional[int] = None
    common_names: Optional[str] = None
    provider_name: Optional[CertificateProviderNameEnum] = None
    cluster_id: Optional[int] = None
    request_callback_url: Optional[AnyUrl] = None


class ClustersLoadBalancingPropertiesSearchRequest(BaseCoreApiModel):
    http_retry_properties: Optional[HttpRetryProperties] = None
    load_balancing_method: Optional[LoadBalancingMethodEnum] = None
    cluster_id: Optional[int] = None


class ClustersMeilisearchPropertiesSearchRequest(BaseCoreApiModel):
    meilisearch_backup_local_retention: Optional[int] = None
    meilisearch_environment: Optional[MeilisearchEnvironmentEnum] = None
    meilisearch_backup_interval: Optional[int] = None
    cluster_id: Optional[int] = None


class ClustersPhpPropertiesSearchRequest(BaseCoreApiModel):
    php_versions: Optional[str] = None
    custom_php_modules_names: Optional[PhpExtensionEnum] = None
    php_ioncube_enabled: Optional[bool] = None
    php_sessions_spread_enabled: Optional[bool] = None
    cluster_id: Optional[int] = None


class ClustersUnixUsersPropertiesSearchRequest(BaseCoreApiModel):
    unix_users_home_directory: Optional[UnixUserHomeDirectoryEnum] = None
    cluster_id: Optional[int] = None


class ClustersWebhookPropertiesSearchRequest(BaseCoreApiModel):
    cluster_id: Optional[int] = None


class CustomConfigSnippetsSearchRequest(BaseCoreApiModel):
    name: Optional[str] = None
    server_software_name: Optional[VirtualHostServerSoftwareNameEnum] = None
    cluster_id: Optional[int] = None
    is_default: Optional[bool] = None


class DatabaseUserGrantsSearchRequest(BaseCoreApiModel):
    cluster_id: Optional[int] = None
    database_id: Optional[int] = None
    database_user_id: Optional[int] = None
    table_name: Optional[str] = None
    privilege_name: Optional[MariadbPrivilegeEnum] = None


class HaproxyListensSearchRequest(BaseCoreApiModel):
    name: Optional[str] = None
    cluster_id: Optional[int] = None
    nodes_group: Optional[NodeGroupEnum] = None
    nodes_ids: Optional[int] = None
    port: Optional[int] = None
    socket_path: Optional[str] = None
    load_balancing_method: Optional[LoadBalancingMethodEnum] = None
    destination_cluster_id: Optional[int] = None


class PassengerAppsSearchRequest(BaseCoreApiModel):
    cluster_id: Optional[int] = None
    port: Optional[int] = None
    app_type: Optional[PassengerAppTypeEnum] = None
    name: Optional[str] = None
    unix_user_id: Optional[int] = None
    environment: Optional[PassengerEnvironmentEnum] = None
    max_pool_size: Optional[int] = None
    is_namespaced: Optional[bool] = None
    cpu_limit: Optional[int] = None
    nodejs_version: Optional[str] = None


class FpmPoolUpdateSettingPairApcEnableCliRequest(BaseCoreApiModel):
    setting: Literal["apc_enable_cli"]
    value: bool


class FpmPoolUpdateSettingPairErrorReportingRequest(BaseCoreApiModel):
    setting: Literal["error_reporting"]
    value: constr(pattern=r"^[A-Z&~_ ]+$", min_length=1, max_length=255)


class FpmPoolUpdateSettingPairMaxExecutionTimeRequest(BaseCoreApiModel):
    setting: Literal["max_execution_time"]
    value: conint(ge=30, le=120)


class FpmPoolUpdateSettingPairMaxFileUploadsRequest(BaseCoreApiModel):
    setting: Literal["max_file_uploads"]
    value: conint(ge=100, le=1000)


class FpmPoolUpdateSettingPairMemoryLimitRequest(BaseCoreApiModel):
    setting: Literal["memory_limit"]
    value: conint(ge=256, le=4096)


class FpmPoolUpdateSettingPairNewrelicBrowserMonitoringAutoInstrumentRequest(
    BaseCoreApiModel
):
    setting: Literal["newrelic_browser_monitoring_auto_instrument"]
    value: bool


class FpmPoolUpdateSettingPairOpcacheFileCacheRequest(BaseCoreApiModel):
    setting: Literal["opcache_file_cache"]
    value: bool


class FpmPoolUpdateSettingPairOpcacheMemoryConsumptionRequest(BaseCoreApiModel):
    setting: Literal["opcache_memory_consumption"]
    value: conint(ge=192, le=1024)


class FpmPoolUpdateSettingPairOpcacheValidateTimestampsRequest(BaseCoreApiModel):
    setting: Literal["opcache_validate_timestamps"]
    value: bool


class FpmPoolUpdateSettingPairPostMaxSizeRequest(BaseCoreApiModel):
    setting: Literal["post_max_size"]
    value: conint(ge=32, le=256)


class FpmPoolUpdateSettingPairSessionGcMaxlifetimeRequest(BaseCoreApiModel):
    setting: Literal["session_gc_maxlifetime"]
    value: conint(ge=1440, le=14400)


class FpmPoolUpdateSettingPairShortOpenTagRequest(BaseCoreApiModel):
    setting: Literal["short_open_tag"]
    value: bool


class FpmPoolUpdateSettingPairTidewaysApiKeyRequest(BaseCoreApiModel):
    setting: Literal["tideways_api_key"]
    value: constr(pattern=r"^[a-zA-Z0-9_]+$", min_length=16, max_length=32)


class FpmPoolUpdateSettingPairTidewaysSampleRateRequest(BaseCoreApiModel):
    setting: Literal["tideways_sample_rate"]
    value: conint(ge=1, le=100)


class FpmPoolUpdateSettingPairUploadMaxFilesizeRequest(BaseCoreApiModel):
    setting: Literal["upload_max_filesize"]
    value: conint(ge=32, le=256)


class FpmPoolUpdateSettingPairOpcacheInternedStringsBufferRequest(BaseCoreApiModel):
    setting: Literal["opcache_interned_strings_buffer"]
    value: conint(ge=8, le=4095)


class FpmPoolUpdateSettingPairRequest(RootCoreApiModel):
    root: (
        FpmPoolUpdateSettingPairApcEnableCliRequest
        | FpmPoolUpdateSettingPairOpcacheFileCacheRequest
        | FpmPoolUpdateSettingPairOpcacheValidateTimestampsRequest
        | FpmPoolUpdateSettingPairShortOpenTagRequest
        | FpmPoolUpdateSettingPairErrorReportingRequest
        | FpmPoolUpdateSettingPairOpcacheMemoryConsumptionRequest
        | FpmPoolUpdateSettingPairOpcacheInternedStringsBufferRequest
        | FpmPoolUpdateSettingPairSessionGcMaxlifetimeRequest
        | FpmPoolUpdateSettingPairMaxExecutionTimeRequest
        | FpmPoolUpdateSettingPairMaxFileUploadsRequest
        | FpmPoolUpdateSettingPairMemoryLimitRequest
        | FpmPoolUpdateSettingPairPostMaxSizeRequest
        | FpmPoolUpdateSettingPairUploadMaxFilesizeRequest
        | FpmPoolUpdateSettingPairTidewaysApiKeyRequest
        | FpmPoolUpdateSettingPairTidewaysSampleRateRequest
        | FpmPoolUpdateSettingPairNewrelicBrowserMonitoringAutoInstrumentRequest
    ) = Field(..., discriminator="setting")


class FpmPoolUpdateSettingsRequest(RootCoreApiModel):
    root: list[FpmPoolUpdateSettingPairRequest]


class StandardsScanVerdictEnum(StrEnum):
    GREAT = "great"
    GOOD = "good"
    FINE = "fine"
    BAD = "bad"


class StandardsScanCheckStatusEnum(StrEnum):
    REGISTERING_DOMAINS = "registering_domains"
    TESTING_DOMAINS = "testing_domains"
    GENERATING_REPORT = "generating_report"
    COMPLETED = "completed"
    CANCELLED = "cancelled"
    REGISTRATION_FAILED = "registration_failed"


class StandardsScanDnssecStatusEnum(StrEnum):
    SIGNED = "signed"
    NOT_CONFIGURED = "not_configured"
    INVALID_SIGNATURE = "invalid_signature"
    UNSUPPORTED_ALGORITHM = "unsupported_algorithm"
    RESOLVER_ERROR = "resolver_error"
    DNS_ERROR = "dns_error"


class StandardsScanDomainCheckStatusEnum(StrEnum):
    COMPLETED = "completed"
    RESULTS_UNAVAILABLE = "results_unavailable"


class StandardsScanHttpsRedirectEnum(StrEnum):
    ENFORCED = "enforced"
    NOT_ENFORCED = "not_enforced"
    HTTP_NOT_AVAILABLE = "http_not_available"
    HTTPS_NOT_AVAILABLE = "https_not_available"


class StandardsScanScores(BaseCoreApiModel):
    great: float
    good: float
    fine: float
    bad: float


class StandardsScanNameserverAddresses(BaseCoreApiModel):
    ipv4: Dict[str, bool]
    ipv6: Dict[str, bool]


class StandardsScanReachability(BaseCoreApiModel):
    nameserver_reachable: Dict[str, StandardsScanNameserverAddresses]
    website_ipv4_reachable: Dict[str, Optional[bool]]
    website_ipv6_reachable: Dict[str, Optional[bool]]
    verdict: StandardsScanVerdictEnum


class StandardsScanDns(BaseCoreApiModel):
    dnssec_status: StandardsScanDnssecStatusEnum
    caa_enabled: bool
    verdict: StandardsScanVerdictEnum


class StandardsScanHttps(BaseCoreApiModel):
    ipv4_enabled: bool
    ipv6_enabled: bool
    redirect: StandardsScanHttpsRedirectEnum
    hsts: bool
    verdict: StandardsScanVerdictEnum


class StandardsScanSecurityTxt(BaseCoreApiModel):
    enabled: bool
    verdict: StandardsScanVerdictEnum


class StandardsScanSecurityHeaders(BaseCoreApiModel):
    x_frame_options_enabled: bool
    x_content_type_options_enabled: bool
    content_security_policy_enabled: bool
    referrer_policy_enabled: bool
    verdict: StandardsScanVerdictEnum


class StandardsScanDomainResult(BaseCoreApiModel):
    domain: str
    check_status: StandardsScanDomainCheckStatusEnum
    verdict: StandardsScanVerdictEnum
    scores: StandardsScanScores
    reachability: StandardsScanReachability
    dns: StandardsScanDns
    https: StandardsScanHttps
    security_txt: StandardsScanSecurityTxt
    security_headers: StandardsScanSecurityHeaders


class StandardsScanResults(BaseCoreApiModel):
    check_status: StandardsScanCheckStatusEnum
    scores: Optional[StandardsScanScores] = None
    domains: List[StandardsScanDomainResult]


class StandardsScanIncludes(BaseCoreApiModel):
    cluster: Optional[ClusterResource]


class StandardsScanResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    cluster_id: int
    started_at: datetime
    domain_routers_ids: List[int]
    deployment_status: DeploymentStatusEnum
    includes: StandardsScanIncludes


class StandardsScansSearchRequest(BaseCoreApiModel):
    cluster_id: Optional[int] = None


class ScheduledActionEnum(StrEnum):
    XGRADE_NODE = "xgrade_node"
    CREATE_NODE_ADD_ON = "create_node_add_on"
    UPDATE_CLUSTER_NODES = "update_cluster_nodes"
    RESTART_NODE = "restart_node"


class ScheduledActionDataXgradeNode(BaseCoreApiModel):
    data_type: Literal["xgrade_node"] = "xgrade_node"
    node_id: int
    product_id: int
    original_product_id: int


class ScheduledActionDataCreateNodeAddOn(BaseCoreApiModel):
    data_type: Literal["create_node_add_on"] = "create_node_add_on"
    node_id: int
    product_id: int
    quantity: conint(gt=0, le=4294967295)


class ScheduledActionDataUpdateClusterNodes(BaseCoreApiModel):
    data_type: Literal["update_cluster_nodes"] = "update_cluster_nodes"
    cluster_id: int


class ScheduledActionDataRestartNodes(BaseCoreApiModel):
    data_type: Literal["restart_nodes"] = "restart_nodes"
    node_ids: List[int]


class ScheduledActionIncludes(BaseCoreApiModel):
    cluster: Optional[ClusterResource]


class ScheduledActionResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    action: ScheduledActionEnum
    data: Union[
        ScheduledActionDataXgradeNode,
        ScheduledActionDataCreateNodeAddOn,
        ScheduledActionDataUpdateClusterNodes,
        ScheduledActionDataRestartNodes,
    ] = Field(..., discriminator="data_type")
    scheduled_at: datetime
    cluster_id: int
    task_collection_uuid: Optional[UUID4]
    deployment_status: DeploymentStatusEnum
    includes: ScheduledActionIncludes


class ScheduledActionUpdateRequest(BaseCoreApiModel):
    scheduled_at: Optional[datetime] = None


class ScheduledActionsSearchRequest(BaseCoreApiModel):
    action: Optional[ScheduledActionEnum] = None
    task_collection_uuid: Optional[UUID4] = None


class HealthCheckCategoryEnum(StrEnum):
    HOSTING_SECURITY = "hosting_security"
    APPLICATION_SECURITY = "application_security"
    PERFORMANCE = "performance"


class HealthCheckSeverityEnum(StrEnum):
    RECOMMENDATION = "recommendation"
    WARNING = "warning"
    CRITICAL = "critical"


class HealthCheckTypeEnum(StrEnum):
    TOO_LITTLE_MEMORY_FOR_MARIADB = 'Too little memory for MariaDB'
    FPM_POOL_S_PHP_VERSION_GETS_NO_MORE_SECURITY_UPDATES = (
        'FPM pool\'s PHP version gets no more security updates'
    )
    UNIX_USER_S_PHP_VERSION_GETS_NO_MORE_SECURITY_UPDATES = (
        'UNIX user\'s PHP version gets no more security updates'
    )
    DATABASE_ENCRYPTION_OFF = 'Database encryption off'
    AUTOMATIC_OPERATING_SYSTEM_UPDATES_OFF = 'Automatic operating system updates off'
    DATABASE_OPTIMISING_OFF = 'Database optimising off'
    QUIC_OFF_FOR_DOMAIN = 'QUIC off for domain'
    WORDPRESS_DATABASE_INDEXES_MISSING = 'WordPress database indexes missing'
    WOOCOMMERCE_HPOS_OFF = 'WooCommerce HPOS off'
    SERVER_CRON_OFF_FOR_WORDPRESS = 'Server cron off for WordPress'
    INSECURE_CMS_VERSION = 'Insecure CMS version'
    PHPMYADMIN_OPEN_TO_EVERYONE = 'phpMyAdmin open to everyone'
    PASSWORD_LOGIN_ON_FOR_UNIX_USER = 'Password login on for UNIX user'
    SERVICE_OPEN_TO_EVERYONE = 'Service open to everyone'
    CERTIFICATE_EXPIRED = 'Certificate expired'
    SECURITY_TXT_POLICY_EXPIRED = 'security.txt policy expired'


class HealthCheckDataAutomaticOperatingSystemUpdatesOff(BaseCoreApiModel):
    check_type: Literal['Automatic operating system updates off'] = (
        'Automatic operating system updates off'
    )


class HealthCheckDataCertificateExpired(BaseCoreApiModel):
    check_type: Literal['Certificate expired'] = (
        'Certificate expired'
    )


class HealthCheckDataDatabaseEncryptionOff(BaseCoreApiModel):
    check_type: Literal['Database encryption off'] = (
        'Database encryption off'
    )


class HealthCheckDataDatabaseOptimisingOff(BaseCoreApiModel):
    check_type: Literal['Database optimising off'] = (
        'Database optimising off'
    )


class HealthCheckDataFirewallRuleOpenToEveryone(BaseCoreApiModel):
    check_type: Literal['Service open to everyone'] = (
        'Service open to everyone'
    )


class HealthCheckDataFpmPoolPhpVersionWithoutSecurityUpdates(BaseCoreApiModel):
    check_type: Literal["FPM pool's PHP version gets no more security updates"] = (
        "FPM pool's PHP version gets no more security updates"
    )
    security_support_ends_at: Optional[datetime]


class HealthCheckDataInsecureCmsVersion(BaseCoreApiModel):
    check_type: Literal['Insecure CMS version'] = (
        'Insecure CMS version'
    )
    version: str


class HealthCheckDataPasswordLoginOnForUnixUser(BaseCoreApiModel):
    check_type: Literal['Password login on for UNIX user'] = (
        'Password login on for UNIX user'
    )


class HealthCheckDataPhpmyadminOpenToEveryone(BaseCoreApiModel):
    check_type: Literal['phpMyAdmin open to everyone'] = (
        'phpMyAdmin open to everyone'
    )


class HealthCheckDataQuicOffForDomainRouter(BaseCoreApiModel):
    check_type: Literal['QUIC off for domain'] = (
        'QUIC off for domain'
    )


class HealthCheckDataSecurityTxtPolicyExpired(BaseCoreApiModel):
    check_type: Literal['security.txt policy expired'] = (
        'security.txt policy expired'
    )


class HealthCheckDataServerCronOffForWordpress(BaseCoreApiModel):
    check_type: Literal['Server cron off for WordPress'] = (
        'Server cron off for WordPress'
    )


class HealthCheckDataTooLittleMemoryForMariadb(BaseCoreApiModel):
    check_type: Literal['Too little memory for MariaDB'] = (
        'Too little memory for MariaDB'
    )
    current_bytes: int
    target_bytes: int


class HealthCheckDataUnixUserPhpVersionWithoutSecurityUpdates(BaseCoreApiModel):
    check_type: Literal["UNIX user's PHP version gets no more security updates"] = (
        (
            "UNIX user's PHP version gets no more security updates"
        )
    )
    security_support_ends_at: Optional[datetime]


class HealthCheckDataWoocommerceHposOff(BaseCoreApiModel):
    check_type: Literal['WooCommerce HPOS off'] = (
        'WooCommerce HPOS off'
    )


class HealthCheckDataWordpressDatabaseIndexesMissing(BaseCoreApiModel):
    check_type: Literal['WordPress database indexes missing'] = (
        'WordPress database indexes missing'
    )


class HealthCheckMotivationResource(BaseCoreApiModel):
    summary: constr(pattern=r"^[ -~\n]+$", min_length=1, max_length=65535)
    advantages: List[str]
    tradeoffs: List[str]
    recommended_cases: List[str]
    documentation_url: AnyUrl


class HealthCheckIncludes(BaseCoreApiModel):
    cluster: Optional[ClusterResource]


class HealthCheckResource(BaseCoreApiModel):
    id: int
    created_at: datetime
    updated_at: datetime
    cluster_id: int
    check_type: HealthCheckTypeEnum
    category: HealthCheckCategoryEnum
    healthy: bool
    since: datetime
    severity: HealthCheckSeverityEnum
    silenced_at: Optional[datetime]
    object_model_name: ObjectModelNameEnum
    object_id: int
    data: Union[
        HealthCheckDataTooLittleMemoryForMariadb
        | HealthCheckDataFpmPoolPhpVersionWithoutSecurityUpdates
        | HealthCheckDataUnixUserPhpVersionWithoutSecurityUpdates
        | HealthCheckDataDatabaseEncryptionOff
        | HealthCheckDataAutomaticOperatingSystemUpdatesOff
        | HealthCheckDataDatabaseOptimisingOff
        | HealthCheckDataQuicOffForDomainRouter
        | HealthCheckDataWordpressDatabaseIndexesMissing
        | HealthCheckDataWoocommerceHposOff
        | HealthCheckDataServerCronOffForWordpress
        | HealthCheckDataInsecureCmsVersion
        | HealthCheckDataPhpmyadminOpenToEveryone
        | HealthCheckDataPasswordLoginOnForUnixUser
        | HealthCheckDataFirewallRuleOpenToEveryone
        | HealthCheckDataCertificateExpired
        | HealthCheckDataSecurityTxtPolicyExpired
    ] = Field(..., discriminator="check_type")
    motivation: HealthCheckMotivationResource
    deployment_status: DeploymentStatusEnum
    includes: HealthCheckIncludes


NestedPathsDict.model_rebuild()
CompositeSpecificationSatisfyResult.model_rebuild()
CompositeSpecificationSatisfyResultResource.model_rebuild()
PolicyResultResource.model_rebuild()
