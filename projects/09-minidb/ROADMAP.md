# MiniDB roadmap (FIXED: 20 phases, never add phases)

## Phase 1 — Lexer
- [x] 1.1 Token types and keyword table
- [x] 1.2 Lexer: identifiers, keywords, numbers, strings, operators, comments, line/col positions
- [x] 1.3 Quoted identifiers and escaped quotes in strings
- [x] 1.4 Friendly lexer errors with a caret pointing at the position
- [x] 1.5 Statement splitter for multi-statement scripts
- [x] 1.6 Token stream with peek/expect helper class

## Phase 2 — AST
- [x] 2.1 Expression nodes (literal, column, unary, binary, function call)
- [x] 2.2 Statement nodes (select, insert, update, delete)
- [x] 2.3 DDL nodes (create/drop table, create/drop index)
- [x] 2.4 Pretty-printer back to SQL
- [x] 2.5 AST visitor and walker helpers
- [ ] 2.6 AST equality and S-expression dump for tests

## Phase 3 — Expression parser
- [ ] 3.1 Pratt parser skeleton with precedence table
- [ ] 3.2 Arithmetic and comparison operators
- [ ] 3.3 AND / OR / NOT
- [ ] 3.4 IS NULL, BETWEEN, IN, LIKE
- [ ] 3.5 Function calls and CASE expressions
- [ ] 3.6 Parenthesised expressions and parse errors

## Phase 4 — Statement parser
- [ ] 4.1 SELECT list, FROM, WHERE
- [ ] 4.2 ORDER BY, LIMIT, OFFSET
- [ ] 4.3 INSERT (values and multi-row)
- [ ] 4.4 UPDATE and DELETE
- [ ] 4.5 CREATE TABLE with column constraints
- [ ] 4.6 DROP TABLE, CREATE INDEX, DROP INDEX

## Phase 5 — Types and values
- [ ] 5.1 Type system (INTEGER, REAL, TEXT, BOOLEAN)
- [ ] 5.2 NULL semantics and three-valued logic
- [ ] 5.3 Type coercion and comparison rules
- [ ] 5.4 Value serialization to bytes
- [ ] 5.5 Row encoding and decoding
- [ ] 5.6 Column constraints checker (NOT NULL, DEFAULT, UNIQUE)

## Phase 6 — Catalog
- [ ] 6.1 Schema objects (table, column, index)
- [ ] 6.2 In-memory catalog with lookup
- [ ] 6.3 Catalog persistence
- [ ] 6.4 Name resolution and ambiguity errors
- [ ] 6.5 Schema validation of statements
- [ ] 6.6 ALTER TABLE ADD COLUMN

## Phase 7 — Pages and pager
- [ ] 7.1 Fixed-size page format
- [ ] 7.2 File pager (read/write pages)
- [ ] 7.3 Page cache with LRU eviction
- [ ] 7.4 Free-page list
- [ ] 7.5 Slotted pages for variable-length rows
- [ ] 7.6 Page checksums
- [ ] 7.7 File header and magic number

## Phase 8 — B-tree
- [ ] 8.1 In-memory B-tree node and search
- [ ] 8.2 Insert with node splitting
- [ ] 8.3 Delete with merge/redistribute
- [ ] 8.4 Range scans via leaf links
- [ ] 8.5 Page-backed B-tree nodes
- [ ] 8.6 Overflow pages for large values
- [ ] 8.7 B-tree invariant checker and property tests

## Phase 9 — Table storage
- [ ] 9.1 Rowid allocation
- [ ] 9.2 Table heap over the B-tree
- [ ] 9.3 Insert/get/delete row API
- [ ] 9.4 Full table scan iterator
- [ ] 9.5 Update in place vs relocate
- [ ] 9.6 Primary key support

## Phase 10 — Executor basics
- [ ] 10.1 Volcano-style operator interface
- [ ] 10.2 Scan and Filter operators
- [ ] 10.3 Project operator and expression evaluator
- [ ] 10.4 Limit and Offset
- [ ] 10.5 Sort operator
- [ ] 10.6 INSERT/UPDATE/DELETE executors
- [ ] 10.7 DDL executors

## Phase 11 — Aggregation
- [ ] 11.1 COUNT, SUM, AVG, MIN, MAX
- [ ] 11.2 GROUP BY operator
- [ ] 11.3 HAVING
- [ ] 11.4 DISTINCT
- [ ] 11.5 Aggregate parse and validation
- [ ] 11.6 GROUP_CONCAT and statistics aggregates

## Phase 12 — Joins
- [ ] 12.1 Join parsing (INNER, LEFT, CROSS)
- [ ] 12.2 Nested-loop join
- [ ] 12.3 Hash join
- [ ] 12.4 Left outer join semantics
- [ ] 12.5 Multi-way joins and aliases
- [ ] 12.6 Self joins and qualified names

## Phase 13 — Indexes
- [ ] 13.1 Secondary index structure over B-tree
- [ ] 13.2 Index maintenance on DML
- [ ] 13.3 Unique indexes
- [ ] 13.4 Index scan operator
- [ ] 13.5 Composite indexes
- [ ] 13.6 Index-only scans

## Phase 14 — Planner
- [ ] 14.1 Logical plan tree
- [ ] 14.2 AST to logical plan
- [ ] 14.3 Predicate pushdown
- [ ] 14.4 Projection pruning
- [ ] 14.5 Index selection rules
- [ ] 14.6 Physical plan and EXPLAIN output

## Phase 15 — Cost and statistics
- [ ] 15.1 Table statistics (row counts, distinct values)
- [ ] 15.2 ANALYZE statement
- [ ] 15.3 Selectivity estimation
- [ ] 15.4 Cost model for scans and joins
- [ ] 15.5 Join ordering
- [ ] 15.6 Join algorithm choice

## Phase 16 — Subqueries and more SQL
- [ ] 16.1 Scalar subqueries
- [ ] 16.2 IN / EXISTS subqueries
- [ ] 16.3 Correlated subqueries
- [ ] 16.4 UNION / INTERSECT / EXCEPT
- [ ] 16.5 Common table expressions
- [ ] 16.6 Views

## Phase 17 — Transactions
- [ ] 17.1 BEGIN / COMMIT / ROLLBACK statements
- [ ] 17.2 In-memory undo log
- [ ] 17.3 Write-ahead log format
- [ ] 17.4 Commit protocol and fsync
- [ ] 17.5 Crash recovery replay
- [ ] 17.6 Savepoints

## Phase 18 — Concurrency
- [ ] 18.1 Lock manager (shared/exclusive)
- [ ] 18.2 Deadlock detection
- [ ] 18.3 Isolation levels
- [ ] 18.4 Snapshot reads (MVCC-lite)
- [ ] 18.5 Multi-connection simulation
- [ ] 18.6 Concurrency stress tests

## Phase 19 — REPL and tools
- [ ] 19.1 REPL with multi-line input
- [ ] 19.2 Dot commands (.tables, .schema, .explain)
- [ ] 19.3 Table-formatted output
- [ ] 19.4 CSV import/export
- [ ] 19.5 Dump and restore to SQL
- [ ] 19.6 Python DB-API style wrapper
- [ ] 19.7 Query history and line editing

## Phase 20 — Polish and wrap-up
- [ ] 20.1 Error message audit
- [ ] 20.2 Benchmarks
- [ ] 20.3 Fuzz test of the parser
- [ ] 20.4 Sample databases and tutorial
- [ ] 20.5 Architecture doc
- [ ] 20.6 Coverage audit
- [ ] 20.7 Release notes and final README
