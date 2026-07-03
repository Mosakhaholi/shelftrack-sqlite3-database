# Relational Database Application: Shelf Track

## Project Overview
Shelf Track is a comprehensive relational database system designed to model, manage, and query data in a publishing context. Utilizing SQLite3, this application implements a structured one-to-many relationship by splitting data into dedicated `Authors` and `Books` tables, ensuring maximum data integrity and eliminating structural redundancy.

## Core Database Concepts Implemented
* **Relational Schema Design:** Established an engineered relationship between tables utilizing strict data types, Primary Keys (`author_id`), and Foreign Keys to maintain referential integrity.
* **Unified Script Execution:** Built as a single, comprehensive file that handles the entire pipeline sequentially—from database creation and table schemas to data insertion and querying.
* **Advanced Analytical Queries:** Features optimized relational `INNER JOIN` operations and aggregate functions (`COUNT()`, `GROUP BY`) to consolidate data and extract meaningful business insights.

## Key Functional Stages Inside the Script
1. **Schema Initialization:** Automated execution of `CREATE TABLE` commands with proper constraints.
2. **Data Population:** Seeded scripts utilizing `INSERT INTO` commands to populate records across related tables seamlessly.
3. **Data Extraction & Reporting:** Practical query examples that pull consolidated lists matching books to their respective creators and calculating author metrics.
