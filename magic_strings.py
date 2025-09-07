# Константы для работы с JSON-структурой запроса и плана выполнения

# Основные ключи JSON
JSON_QUERY = "query"
JSON_PLAN = "plan"
JSON_STATISTICS = "statistics"
JSON_SETTINGS = "settings"

# Ключи плана выполнения
PLAN_NODE_TYPE = "node_type"
PLAN_PLAN_ROWS = "plan_rows"
PLAN_PLAN_WIDTH = "plan_width"
PLAN_ACTUAL_ROWS = "actual_rows"
PLAN_ACTUAL_TIME = "actual_time"
PLAN_TOTAL_COST = "total_cost"
PLAN_STARTUP_COST = "startup_cost"
PLAN_SORT_KEY = "sort_key"
PLAN_SORT_METHOD = "sort_method"
PLAN_SORT_SPACE_USED = "sort_space_used"
PLAN_PLANS = "plans"
PLAN_PARENT_RELATIONSHIP = "parent_relationship"
PLAN_RELATION_NAME = "relation_name"
PLAN_ALIAS = "alias"
PLAN_FILTER = "filter"
PLAN_HASH_CONDITION = "hash_condition"
PLAN_JOIN_TYPE = "join_type"
PLAN_INDEX_NAME = "index_name"
PLAN_INDEX_CONDITION = "index_condition"

# Типы узлов плана
NODE_TYPE_SORT = "Sort"
NODE_TYPE_HASH_JOIN = "Hash Join"
NODE_TYPE_SEQ_SCAN = "Seq Scan"
NODE_TYPE_HASH = "Hash"
NODE_TYPE_INDEX_SCAN = "Index Scan"
NODE_TYPE_NESTED_LOOP = "Nested Loop"
NODE_TYPE_MATERIALIZE = "Materialize"
NODE_TYPE_INDEX_ONLY_SCAN = "Index Only Scan"

# Типы соединений
JOIN_TYPE_INNER = "INNER"
JOIN_TYPE_LEFT = "LEFT"
JOIN_TYPE_RIGHT = "RIGHT"
JOIN_TYPE_FULL = "FULL"
JOIN_TYPE_OUTER = "OUTER"

# Отношения родитель-потомок
PARENT_RELATIONSHIP_OUTER = "Outer"
PARENT_RELATIONSHIP_INNER = "Inner"
PARENT_RELATIONSHIP_SUBPLAN = "SubPlan"

# Ключи статистики
STATS_EXECUTION_TIME = "execution_time"
STATS_PLANNING_TIME = "planning_time"
STATS_SHARED_HIT_BLOCKS = "shared_hit_blocks"
STATS_SHARED_READ_BLOCKS = "shared_read_blocks"
STATS_TEMP_WRITE_BLOCKS = "temp_write_blocks"
STATS_TEMP_READ_BLOCKS = "temp_read_blocks"

# Ключи настроек
SETTINGS_WORK_MEM = "work_mem"
SETTINGS_SHARED_BUFFERS = "shared_buffers"
SETTINGS_EFFECTIVE_CACHE_SIZE = "effective_cache_size"
SETTINGS_RANDOM_PAGE_COST = "random_page_cost"
SETTINGS_SEQ_PAGE_COST = "seq_page_cost"

"""

# Названия таблиц и алиасов
TABLE_ORDERS = "orders"
TABLE_CUSTOMERS = "customers"
TABLE_ORDER_ITEMS = "order_items"
TABLE_PRODUCTS = "products"
ALIAS_ORDERS = "o"
ALIAS_CUSTOMERS = "c"
ALIAS_ORDER_ITEMS = "oi"
ALIAS_PRODUCTS = "p"

# Названия полей таблиц
FIELD_ORDER_ID = "order_id"
FIELD_CUSTOMER_ID = "customer_id"
FIELD_NAME = "name"
FIELD_PRODUCT_NAME = "product_name"
FIELD_PRODUCT_ID = "product_id"
FIELD_QUANTITY = "quantity"
FIELD_ORDER_DATE = "order_date"
FIELD_COUNTRY = "country"

# Условия фильтрации
FILTER_COUNTRY_USA = "country = 'USA'"
FILTER_ORDER_DATE_2023 = "order_date >= '2023-01-01'"

# Индексы
INDEX_CUSTOMERS_COUNTRY = "idx_customers_country"
INDEX_PRODUCTS_PRIMARY = "pk_products"

# Методы сортировки
SORT_METHOD_QUICKSORT = "quicksort"
SORT_METHOD_EXTERNAL_MERGE = "external merge"
SORT_METHOD_IN_MEMORY_MERGE = "in-memory merge"

# Единицы измерения
UNIT_MB = "MB"
UNIT_GB = "GB"

# Константы для значений
VALUE_USA = "USA"
VALUE_DATE_2023_01_01 = "2023-01-01"

# Константы для SQL выражений
SQL_SELECT = "SELECT"
SQL_FROM = "FROM"
SQL_JOIN = "JOIN"
SQL_ON = "ON"
SQL_WHERE = "WHERE"
SQL_AND = "AND"
SQL_ORDER_BY = "ORDER BY"
SQL_DESC = "DESC"
SQL_INNER_JOIN = "INNER JOIN"
SQL_LEFT_JOIN = "LEFT JOIN"
SQL_RIGHT_JOIN = "RIGHT JOIN"
SQL_FULL_JOIN = "FULL JOIN"
"""