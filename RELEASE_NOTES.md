# Sales Order EOM Automation - Odoo 20

Module: `bhs_sales`
Version: `20.0.1.0.0`

## Changes

Previous-month EOM now handles January; year-to-date filters use user context date; report uses Odoo 20 query APIs.

## Verification

Confirmed sale order, EOM total and report project through CE/EE API. Complete Free suite: 203 tests per CE/EE edition; zero test failures or errors.

## Limits

Production multi-currency data and real v19 upgrade unverified.
