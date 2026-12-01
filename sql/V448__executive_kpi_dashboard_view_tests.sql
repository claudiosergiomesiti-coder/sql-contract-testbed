BEGIN;
 
SELECT plan(2);
 
SELECT has_view(
    'public',
    'executive_kpi_dashboard_view',
    'La vista existe'
);
 
SELECT is(
    (
        SELECT COUNT(*)::integer
        FROM executive_kpi_dashboard_view
    ),
    0,
    'Inicialmente no existen KPI'
);
 
SELECT * FROM finish();
 
ROLLBACK;