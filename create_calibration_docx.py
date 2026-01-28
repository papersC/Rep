"""
Script to generate comprehensive DOCX calibration report
"""
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE

def create_calibration_report():
    doc = Document()
    
    # Title Page
    title = doc.add_heading('MaaS Agent-Based Model Calibration Report', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    subtitle = doc.add_paragraph('Centralized vs Decentralized Model Alignment Analysis')
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitle.runs[0].font.size = Pt(14)
    
    date_para = doc.add_paragraph('Date: January 20, 2026')
    date_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_page_break()
    
    # Executive Summary
    doc.add_heading('Executive Summary', 1)
    
    doc.add_paragraph(
        'This report provides a comprehensive calibration analysis of two Multi-Agent Simulation (MaaS) '
        'Agent-Based Models (ABMs)—one centralized and one decentralized—to ensure they are identical '
        'in all non-institutional aspects.'
    )
    
    # Models analyzed
    doc.add_heading('Models Analyzed', 2)
    models = doc.add_paragraph()
    models.add_run('Centralized Model: ').bold = True
    models.add_run('ABM_ETOP_framework (https://github.com/Rebeccca2000/ABM_ETOP_framework.git)\n')
    models.add_run('Decentralized Model: ').bold = True
    models.add_run('maas_decentralised_with_market (https://github.com/Rebeccca2000/maas_decentralised_with_market.git)')
    
    # Key Findings
    doc.add_heading('Key Findings', 2)
    
    findings_table = doc.add_table(rows=9, cols=4)
    findings_table.style = 'Light Grid Accent 1'
    
    # Header row
    header_cells = findings_table.rows[0].cells
    header_cells[0].text = 'Category'
    header_cells[1].text = 'Status'
    header_cells[2].text = 'Severity'
    header_cells[3].text = 'Priority'
    
    # Data rows
    categories = [
        ('A. Simulation Environment', 'Mismatched', 'CRITICAL', 'P1'),
        ('B. Demand Generation', 'Mismatched', 'CRITICAL', 'P1'),
        ('C. Mode & Service Availability', 'Partial', 'HIGH', 'P2'),
        ('D. Agent Attributes', 'Mismatched', 'CRITICAL', 'P1'),
        ('E. Provider Attributes', 'Mismatched', 'CRITICAL', 'P1'),
        ('F. Decision Algorithms', 'Partial', 'HIGH', 'P2'),
        ('G. Pricing Mechanics', 'Partial', 'MEDIUM', 'P3'),
        ('M. Output Consistency', 'Different', 'MEDIUM', 'P3'),
    ]
    
    for i, (cat, status, severity, priority) in enumerate(categories, 1):
        row_cells = findings_table.rows[i].cells
        row_cells[0].text = cat
        row_cells[1].text = status
        row_cells[2].text = severity
        row_cells[3].text = priority
    
    doc.add_page_break()
    
    # Critical Mismatches
    doc.add_heading('Critical Mismatches', 1)
    
    doc.add_heading('1. Simulation Environment Parameters', 2)
    
    env_table = doc.add_table(rows=7, cols=4)
    env_table.style = 'Light Grid Accent 1'
    
    env_header = env_table.rows[0].cells
    env_header[0].text = 'Parameter'
    env_header[1].text = 'Centralized'
    env_header[2].text = 'Decentralized'
    env_header[3].text = 'Difference'
    
    env_data = [
        ('Grid Size', '85×85', '25×25', '340%'),
        ('Population', '130', '20', '650%'),
        ('Simulation Steps', '120', '100', '20%'),
        ('BPR Alpha (α)', '0.03', '0.15', '5×'),
        ('BPR Beta (β)', '1.5', '4.0', '2.67×'),
        ('Background Traffic', '120 vehicles', '0', 'Missing'),
    ]
    
    for i, (param, cent, decent, diff) in enumerate(env_data, 1):
        row = env_table.rows[i].cells
        row[0].text = param
        row[1].text = cent
        row[2].text = decent
        row[3].text = diff
    
    doc.add_heading('2. Agent Behavioral Parameters', 2)
    
    agent_table = doc.add_table(rows=5, cols=4)
    agent_table.style = 'Light Grid Accent 1'
    
    agent_header = agent_table.rows[0].cells
    agent_header[0].text = 'Parameter'
    agent_header[1].text = 'Centralized'
    agent_header[2].text = 'Decentralized'
    agent_header[3].text = 'Difference'
    
    agent_data = [
        ('VOT Low Income', '5', '0.13', '40×'),
        ('VOT Middle Income', '10', '0.25', '40×'),
        ('VOT High Income', '20', '0.50', '40×'),
        ('ASC Car', '0', '-1,000,000', 'Extreme test value'),
    ]
    
    for i, (param, cent, decent, diff) in enumerate(agent_data, 1):
        row = agent_table.rows[i].cells
        row[0].text = param
        row[1].text = cent
        row[2].text = decent
        row[3].text = diff
    
    doc.add_page_break()

    # Provider Parameters
    doc.add_heading('3. Provider Parameters', 2)

    provider_table = doc.add_table(rows=7, cols=4)
    provider_table.style = 'Light Grid Accent 1'

    prov_header = provider_table.rows[0].cells
    prov_header[0].text = 'Provider'
    prov_header[1].text = 'Centralized'
    prov_header[2].text = 'Decentralized'
    prov_header[3].text = 'Difference'

    prov_data = [
        ('UberLike1 Capacity', '15', '50', '3.3×'),
        ('UberLike1 Price', '$15.5', '$1.2', '13×'),
        ('UberLike2 Capacity', '19', '30', '1.6×'),
        ('UberLike2 Price', '$16.5', '$1.0', '16.5×'),
        ('BikeShare1 Price', '$2.5', '$0.5', '5×'),
        ('BikeShare2 Capacity', '12', '8', '1.5×'),
    ]

    for i, (param, cent, decent, diff) in enumerate(prov_data, 1):
        row = provider_table.rows[i].cells
        row[0].text = param
        row[1].text = cent
        row[2].text = decent
        row[3].text = diff

    # Demographics
    doc.add_heading('4. Population Demographics', 2)

    demo_table = doc.add_table(rows=6, cols=4)
    demo_table.style = 'Light Grid Accent 1'

    demo_header = demo_table.rows[0].cells
    demo_header[0].text = 'Attribute'
    demo_header[1].text = 'Centralized'
    demo_header[2].text = 'Decentralized'
    demo_header[3].text = 'Status'

    demo_data = [
        ('Income Weights', '[0.5, 0.3, 0.2]', '[0.3, 0.5, 0.2]', 'Inverted'),
        ('Health Weights', '[0.9, 0.1]', '[0.8, 0.2]', 'Different'),
        ('Payment Weights', '[0.8, 0.2]', '[0.7, 0.3]', 'Different'),
        ('Disability Weights', '[0.2, 0.8]', '[0.1, 0.9]', 'Different'),
        ('Tech Access Weights', '[0.95, 0.05]', '[0.85, 0.15]', 'Different'),
    ]

    for i, (attr, cent, decent, status) in enumerate(demo_data, 1):
        row = demo_table.rows[i].cells
        row[0].text = attr
        row[1].text = cent
        row[2].text = decent
        row[3].text = status

    doc.add_page_break()

    # Detailed Analysis by Category
    doc.add_heading('Detailed Analysis by Category', 1)

    # Category A
    doc.add_heading('A. Simulation Environment', 2)

    doc.add_heading('A.1 Time Parameters', 3)
    doc.add_paragraph(
        'Issue: Different simulation horizons. Centralized runs 120 steps, Decentralized defaults to 100 steps.'
    )

    doc.add_paragraph('Recommended Fix:', style='Heading 4')
    fix_a1 = doc.add_paragraph(
        'Decentralized (run_decentralized_model.py): Change default total_steps from 100 to 120'
    )
    fix_a1.style = 'List Bullet'

    doc.add_heading('A.2 Space Parameters', 3)
    doc.add_paragraph(
        'Issue: Drastically different grid sizes. Centralized uses 85×85, Decentralized uses 25×25. '
        'This affects travel distances, congestion patterns, and accessibility.'
    )

    doc.add_paragraph('Recommended Fix:', style='Heading 4')
    fix_a2 = doc.add_paragraph(
        'Decentralized (decentralized_abm_model.py): Change grid_width and grid_height from 25 to 85'
    )
    fix_a2.style = 'List Bullet'

    doc.add_heading('A.3 Congestion Parameters (BPR Function)', 3)
    doc.add_paragraph(
        'Issue: Different BPR parameters lead to completely different congestion curves. '
        'Centralized: α=0.03, β=1.5. Decentralized: α=0.15, β=4.0.'
    )

    doc.add_paragraph('Impact:', style='Heading 4')
    impact_list = [
        'Alpha difference (5×): Decentralized has much higher base congestion sensitivity',
        'Beta difference (2.67×): Decentralized has much steeper congestion curve',
        'Background traffic: Centralized adds 120 vehicles, Decentralized has none',
    ]
    for impact in impact_list:
        p = doc.add_paragraph(impact)
        p.style = 'List Bullet'

    doc.add_paragraph('Recommended Fix:', style='Heading 4')
    fix_a3 = doc.add_paragraph(
        'Decentralized: Change alpha from 0.15 to 0.03, beta from 4.0 to 1.5, add 120 background vehicles'
    )
    fix_a3.style = 'List Bullet'

    doc.add_page_break()

    # Category B
    doc.add_heading('B. Demand Generation', 2)

    doc.add_heading('B.1 Population Parameters', 3)
    doc.add_paragraph(
        'Issue: Population size differs by 6.5× (130 vs 20). This fundamentally changes congestion '
        'and demand patterns. Income distribution is also inverted.'
    )

    doc.add_paragraph('Recommended Fix:', style='Heading 4')
    fix_b1_list = [
        'Change num_commuters from 20 to 130',
        'Change income_weights from [0.3, 0.5, 0.2] to [0.5, 0.3, 0.2]',
        'Change health_weights from [0.8, 0.2] to [0.9, 0.1]',
        'Change payment_weights from [0.7, 0.3] to [0.8, 0.2]',
        'Change disability_weights from [0.1, 0.9] to [0.2, 0.8]',
        'Change tech_access_weights from [0.85, 0.15] to [0.95, 0.05]',
    ]
    for fix in fix_b1_list:
        p = doc.add_paragraph(fix)
        p.style = 'List Bullet'

    doc.add_heading('B.2 Random Seeds', 3)
    doc.add_paragraph(
        'Issue: No common random seed control in either model. Results are not reproducible.'
    )

    doc.add_paragraph('Recommended Fix:', style='Heading 4')
    fix_b2 = doc.add_paragraph(
        'Both models: Set RANDOM_SEED = 42 and call random.seed(42) and np.random.seed(42) '
        'before any random operations'
    )
    fix_b2.style = 'List Bullet'

    doc.add_page_break()

    # Category D
    doc.add_heading('D. Agent Attributes (Commuters)', 2)

    doc.add_heading('D.1 Value of Time (VOT)', 3)
    doc.add_paragraph(
        'Issue: Completely different VOT scales. Centralized uses 5/10/20 for low/middle/high income. '
        'Decentralized uses 0.13/0.25/0.50 (40× difference in scale).'
    )

    doc.add_paragraph('Recommended Fix:', style='Heading 4')
    fix_d1 = doc.add_paragraph(
        'Decentralized (decentralized_commuter.py): Change VOT to {low: 5, middle: 10, high: 20}'
    )
    fix_d1.style = 'List Bullet'

    doc.add_heading('D.2 Utility Function Coefficients', 3)
    doc.add_paragraph(
        'Issue: Completely different coefficient structures. Most critically, Decentralized has '
        'extreme ASC values (asc_car = -1,000,000) which appear to be test code designed to force '
        'public transport usage.'
    )

    doc.add_paragraph('Centralized Coefficients:', style='Heading 4')
    cent_coeffs = [
        'beta_C (cost): -0.15',
        'beta_T (time): -0.09',
        'beta_W (walk): -0.04',
        'beta_A (affordability): -0.04',
        'alpha (constant): -0.01',
        'ASC values: 0 for all modes except MaaS bundle (8)',
    ]
    for coeff in cent_coeffs:
        p = doc.add_paragraph(coeff)
        p.style = 'List Bullet'

    doc.add_paragraph('Recommended Fix:', style='Heading 4')
    fix_d2 = doc.add_paragraph(
        'Decentralized: Replace entire _initialize_utility_coefficients method to match centralized '
        'structure. Remove extreme ASC test values (-1,000,000 → 0).'
    )
    fix_d2.style = 'List Bullet'

    doc.add_page_break()

    # Category E
    doc.add_heading('E. Provider Attributes', 2)

    doc.add_heading('E.1 Fleet Sizes and Pricing', 3)
    doc.add_paragraph(
        'Issue: Drastically different capacities and prices. UberLike services have 3× capacity '
        'but 13× lower prices in Decentralized model.'
    )

    doc.add_paragraph('Recommended Fixes:', style='Heading 4')
    fix_e1_list = [
        'UberLike1: Change capacity from 50 to 15, price from $1.2 to $15.5',
        'UberLike2: Change capacity from 30 to 19, price from $1.0 to $16.5',
        'BikeShare1: Change price from $0.5 to $2.5',
        'BikeShare2: Change capacity from 8 to 12, price from $0.4 to $3.0',
    ]
    for fix in fix_e1_list:
        p = doc.add_paragraph(fix)
        p.style = 'List Bullet'

    doc.add_heading('E.2 Public Transport Pricing', 3)
    doc.add_paragraph(
        'Issue: Centralized has peak/off-peak pricing for public transport. Decentralized does not.'
    )

    doc.add_paragraph('Recommended Fix:', style='Heading 4')
    fix_e2_list = [
        'Bus: $2.4 (peak) / $2.0 (off-peak)',
        'Train: $3.0 (peak) / $2.6 (off-peak)',
        'Peak hours: Steps 36-60 and 90-114 (in 144-step day)',
    ]
    for fix in fix_e2_list:
        p = doc.add_paragraph(fix)
        p.style = 'List Bullet'

    doc.add_page_break()

    # Category C
    doc.add_heading('C. Mode & Service Availability', 2)

    doc.add_heading('C.1 Public Transport Network', 3)
    doc.add_paragraph(
        'Issue: Completely different PT network topologies. Centralized has detailed 24-station '
        'network with 4 train lines and 6 bus routes. Decentralized has simplified 5-hub hub-and-spoke.'
    )

    doc.add_paragraph('Centralized Network:', style='Heading 4')
    cent_network = [
        'Train Stations: 24 stations across 4 lines (T2, T3, T5, T6)',
        'Bus Stations: 24 stations across 6 routes',
        'Transfers: 42 defined transfer points with specific times',
    ]
    for item in cent_network:
        p = doc.add_paragraph(item)
        p.style = 'List Bullet'

    doc.add_paragraph('Decentralized Network:', style='Heading 4')
    decent_network = [
        'Bus Routes: Hub-and-spoke (North-South, West-East)',
        'Train Routes: Hub-and-spoke (North-South, West-East)',
        'Stations: 5 hubs (CBD, North, South, East, West)',
        'No explicit transfer times',
    ]
    for item in decent_network:
        p = doc.add_paragraph(item)
        p.style = 'List Bullet'

    doc.add_paragraph('Recommended Fix:', style='Heading 4')
    fix_c1 = doc.add_paragraph(
        'Import centralized station data, routes, and transfers into decentralized model. '
        'Replace hub-spoke topology with detailed network.'
    )
    fix_c1.style = 'List Bullet'

    doc.add_heading('C.2 Routing Algorithms', 3)
    doc.add_paragraph(
        'Issue: Centralized has sophisticated routing (find_optimal_route using Dijkstra-like algorithm). '
        'Decentralized lacks equivalent routing logic.'
    )

    doc.add_paragraph('Recommended Fix:', style='Heading 4')
    fix_c2 = doc.add_paragraph(
        'Implement find_optimal_route method in decentralized model matching centralized logic'
    )
    fix_c2.style = 'List Bullet'

    doc.add_page_break()

    # Recommended Code Fixes
    doc.add_heading('Recommended Code Fixes', 1)

    doc.add_heading('Fix 1: Create Configuration File', 2)
    doc.add_paragraph(
        'Create a new file: maas_decentralised_with_market/maas-decentralised/config.py'
    )

    doc.add_paragraph('Key Parameters to Include:', style='Heading 4')
    config_params = [
        'RANDOM_SEED = 42',
        'SIMULATION_STEPS = 120',
        'GRID_WIDTH = 85, GRID_HEIGHT = 85',
        'NUM_COMMUTERS = 130',
        'INCOME_WEIGHTS = [0.5, 0.3, 0.2]',
        'VALUE_OF_TIME = {low: 5, middle: 10, high: 20}',
        'CONGESTION_ALPHA = 0.03, CONGESTION_BETA = 1.5',
        'BACKGROUND_TRAFFIC_AMOUNT = 120',
        'UBER_LIKE1_CAPACITY = 15, UBER_LIKE1_PRICE = 15.5',
        'UBER_LIKE2_CAPACITY = 19, UBER_LIKE2_PRICE = 16.5',
    ]
    for param in config_params:
        p = doc.add_paragraph(param)
        p.style = 'List Bullet'

    doc.add_heading('Fix 2: Update Model Initialization', 2)
    doc.add_paragraph(
        'File: decentralized_abm_model.py'
    )

    doc.add_paragraph('Changes Required:', style='Heading 4')
    init_changes = [
        'Import config parameters at top of file',
        'Set random.seed(RANDOM_SEED) and np.random.seed(RANDOM_SEED) FIRST',
        'Update __init__ signature to use config defaults',
        'Change grid_width and grid_height to 85',
        'Change num_commuters to 130',
    ]
    for change in init_changes:
        p = doc.add_paragraph(change)
        p.style = 'List Bullet'

    doc.add_heading('Fix 3: Update Commuter Utility Coefficients', 2)
    doc.add_paragraph(
        'File: decentralized_commuter.py, Method: _initialize_utility_coefficients (lines 100-148)'
    )

    doc.add_paragraph('Critical Changes:', style='Heading 4')
    coeff_changes = [
        'Change VOT from {high: 0.50, middle: 0.25, low: 0.13} to {high: 20, middle: 10, low: 5}',
        'Change ASC values from -1,000,000 to 0 (remove extreme test code)',
        'Use base coefficients: beta_C=-0.15, beta_T=-0.09, beta_W=-0.04, beta_A=-0.04',
        'Set asc_bundle to 8 (MaaS bundle preference)',
        'Remove random noise from coefficients',
    ]
    for change in coeff_changes:
        p = doc.add_paragraph(change)
        p.style = 'List Bullet'

    doc.add_heading('Fix 4: Update BPR Congestion Function', 2)
    doc.add_paragraph(
        'File: decentralized_abm_model.py, Method: calculate_bpr_time (line ~640)'
    )

    doc.add_paragraph('Changes Required:', style='Heading 4')
    bpr_changes = [
        'Change alpha from 0.15 to 0.03',
        'Change beta from 4.0 to 1.5',
        'Add background traffic: 120 vehicles',
        'Apply congestion at all times (not just peak)',
        'Use fixed capacity of 10 (not dynamic)',
    ]
    for change in bpr_changes:
        p = doc.add_paragraph(change)
        p.style = 'List Bullet'

    doc.add_page_break()

    # Implementation Plan
    doc.add_heading('Implementation Plan', 1)

    doc.add_heading('Phase 1: Foundation (Week 1) - CRITICAL', 2)
    doc.add_paragraph('Estimated Effort: 8-12 hours')

    phase1_tasks = [
        'Create config.py with all aligned parameters',
        'Set random seeds (RANDOM_SEED = 42)',
        'Align grid size to 85×85',
        'Align population to 130 commuters',
        'Align demographic distributions',
    ]
    for task in phase1_tasks:
        p = doc.add_paragraph(task)
        p.style = 'List Number'

    doc.add_heading('Phase 2: Agent Behavior (Week 2) - CRITICAL', 2)
    doc.add_paragraph('Estimated Effort: 6-8 hours')

    phase2_tasks = [
        'Fix VOT values (5/10/20)',
        'Fix utility coefficients',
        'Remove extreme ASC test values (-1,000,000 → 0)',
        'Add penalty and affordability methods',
    ]
    for task in phase2_tasks:
        p = doc.add_paragraph(task)
        p.style = 'List Number'

    doc.add_heading('Phase 3: Congestion Model (Week 2) - CRITICAL', 2)
    doc.add_paragraph('Estimated Effort: 4-6 hours')

    phase3_tasks = [
        'Align BPR parameters (α=0.03, β=1.5)',
        'Add background traffic (120 vehicles)',
        'Implement time-varying traffic',
    ]
    for task in phase3_tasks:
        p = doc.add_paragraph(task)
        p.style = 'List Number'

    doc.add_heading('Phase 4: Providers (Week 3) - HIGH', 2)
    doc.add_paragraph('Estimated Effort: 3-4 hours')

    phase4_tasks = [
        'Align fleet capacities',
        'Align base prices',
        'Add peak/off-peak PT pricing',
    ]
    for task in phase4_tasks:
        p = doc.add_paragraph(task)
        p.style = 'List Number'

    doc.add_heading('Phase 5: Network (Week 3-4) - MEDIUM', 2)
    doc.add_paragraph('Estimated Effort: 8-12 hours')

    phase5_tasks = [
        'Import centralized PT network',
        'Implement routing algorithm',
        'Add transfer times',
    ]
    for task in phase5_tasks:
        p = doc.add_paragraph(task)
        p.style = 'List Number'

    doc.add_heading('Phase 6: Validation (Week 4) - MEDIUM', 2)
    doc.add_paragraph('Estimated Effort: 4-6 hours')

    phase6_tasks = [
        'Implement common output exporters',
        'Run both models with identical seeds',
        'Compare outputs',
        'Document remaining differences',
    ]
    for task in phase6_tasks:
        p = doc.add_paragraph(task)
        p.style = 'List Number'

    doc.add_page_break()

    # Validation Criteria
    doc.add_heading('Validation Criteria', 1)

    doc.add_heading('Success Metrics', 2)

    doc.add_paragraph('Quantitative Targets:', style='Heading 4')
    quant_targets = [
        'Mode shares within 10% (Total Variation Distance < 0.10)',
        'Average travel times within 10%',
        'Average prices within 10%',
        'Trip success rates within 5%',
        'All configuration parameters match exactly',
    ]
    for target in quant_targets:
        p = doc.add_paragraph(target)
        p.style = 'List Bullet'

    doc.add_paragraph('Qualitative Targets:', style='Heading 4')
    qual_targets = [
        'Identical agent initialization with same seed',
        'Comparable congestion patterns',
        'Comparable accessibility to public transport',
        'Comparable equity outcomes across income groups',
    ]
    for target in qual_targets:
        p = doc.add_paragraph(target)
        p.style = 'List Bullet'

    doc.add_heading('Testing Protocol', 2)

    test_steps = [
        'Set RANDOM_SEED = 42 in both models',
        'Run centralized model for 120 steps with 130 commuters',
        'Export centralized outputs (trip_data.csv, agent_data.csv, system_data.csv)',
        'Reset random seeds',
        'Run decentralized model for 120 steps with 130 commuters',
        'Export decentralized outputs',
        'Run validation_script.py to compare outputs',
        'Review validation report for pass/fail status',
    ]
    for i, step in enumerate(test_steps, 1):
        p = doc.add_paragraph(f'{i}. {step}')

    doc.add_page_break()

    # Output Metrics
    doc.add_heading('Output Metrics Alignment (Table 2)', 1)

    doc.add_heading('Trip-Level Outputs', 2)

    trip_table = doc.add_table(rows=11, cols=3)
    trip_table.style = 'Light Grid Accent 1'

    trip_header = trip_table.rows[0].cells
    trip_header[0].text = 'Metric'
    trip_header[1].text = 'Centralized'
    trip_header[2].text = 'Decentralized'

    trip_data = [
        ('In-vehicle time', 'Available', 'Need to extract'),
        ('Waiting time', 'Available', 'Need to extract'),
        ('Access time', 'Available', 'Need to extract'),
        ('Egress time', 'Available', 'Need to extract'),
        ('Total travel time', 'Available', 'Available'),
        ('Price paid', 'Available', 'Available'),
        ('Subsidy received', 'Available', 'Missing'),
        ('Mode chosen', 'Available', 'Available'),
        ('Trip success', 'Available', 'Available'),
        ('Generalized cost', 'Available', 'Available'),
    ]

    for i, (metric, cent, decent) in enumerate(trip_data, 1):
        row = trip_table.rows[i].cells
        row[0].text = metric
        row[1].text = cent
        row[2].text = decent

    doc.add_heading('Agent-Level Outputs', 2)

    agent_out_table = doc.add_table(rows=7, cols=3)
    agent_out_table.style = 'Light Grid Accent 1'

    agent_out_header = agent_out_table.rows[0].cells
    agent_out_header[0].text = 'Metric'
    agent_out_header[1].text = 'Centralized'
    agent_out_header[2].text = 'Decentralized'

    agent_out_data = [
        ('Trips attempted', 'Available', 'Available'),
        ('Trips completed', 'Available', 'Available'),
        ('Total travel time', 'Available', 'Available'),
        ('Total cost', 'Available', 'Available'),
        ('Total subsidy', 'Available', 'Need to add'),
        ('Consumer surplus', 'Missing', 'Missing'),
    ]

    for i, (metric, cent, decent) in enumerate(agent_out_data, 1):
        row = agent_out_table.rows[i].cells
        row[0].text = metric
        row[1].text = cent
        row[2].text = decent

    doc.add_heading('System-Level Outputs', 2)

    system_table = doc.add_table(rows=8, cols=3)
    system_table.style = 'Light Grid Accent 1'

    system_header = system_table.rows[0].cells
    system_header[0].text = 'Metric'
    system_header[1].text = 'Centralized'
    system_header[2].text = 'Decentralized'

    system_data = [
        ('Mode share', 'Available', 'Available'),
        ('Average travel time', 'Available', 'Available'),
        ('Average price', 'Available', 'Available'),
        ('Total subsidy', 'Available', 'Available'),
        ('Congestion level', 'Available', 'Different calc'),
        ('Income group metrics', 'Available', 'Available'),
        ('Provider utilization', 'Available', 'Available'),
    ]

    for i, (metric, cent, decent) in enumerate(system_data, 1):
        row = system_table.rows[i].cells
        row[0].text = metric
        row[1].text = cent
        row[2].text = decent

    doc.add_page_break()

    # Architectural Differences to Preserve
    doc.add_heading('Architectural Differences to Preserve', 1)

    doc.add_paragraph(
        'After calibration, the following differences should remain as they represent fundamental '
        'institutional design choices:'
    )

    arch_diffs = [
        'Market Clearing Mechanism: Centralized optimization vs decentralized price discovery',
        'Information Structure: Complete information (centralized) vs distributed information (decentralized)',
        'Transaction Costs: Negligible (centralized) vs blockchain gas fees (decentralized)',
        'Pricing Dynamics: Algorithmic pricing (centralized) vs market-based pricing (decentralized)',
        'NFT Marketplace: Not present (centralized) vs active marketplace (decentralized)',
        'Blockchain Integration: Not present (centralized) vs full integration (decentralized)',
    ]
    for diff in arch_diffs:
        p = doc.add_paragraph(diff)
        p.style = 'List Bullet'

    doc.add_paragraph(
        '\nThese differences are intentional and should be documented rather than eliminated. '
        'They represent the core research question: how do centralized vs decentralized institutional '
        'designs affect MaaS system performance?'
    )

    doc.add_page_break()

    # Risk Assessment
    doc.add_heading('Risk Assessment', 1)

    doc.add_heading('Low Risk Changes', 2)
    low_risk = [
        'Configuration parameter alignment',
        'Provider capacity/price updates',
        'Random seed implementation',
        'Demographic distribution changes',
    ]
    for risk in low_risk:
        p = doc.add_paragraph(risk)
        p.style = 'List Bullet'

    doc.add_heading('Medium Risk Changes', 2)
    med_risk = [
        'Utility coefficient restructuring (requires careful testing)',
        'BPR function replacement (affects all travel times)',
        'Population size increase (may affect performance)',
    ]
    for risk in med_risk:
        p = doc.add_paragraph(risk)
        p.style = 'List Bullet'

    doc.add_heading('High Risk Changes', 2)
    high_risk = [
        'PT network replacement (complex, many dependencies)',
        'Routing algorithm implementation (computationally intensive)',
        'Output format changes (may break existing analysis code)',
    ]
    for risk in high_risk:
        p = doc.add_paragraph(risk)
        p.style = 'List Bullet'

    doc.add_paragraph('\nMitigation Strategy:', style='Heading 4')
    mitigation = [
        'Follow phased approach',
        'Test after each change',
        'Maintain Git backups',
        'Use feature branches',
        'Document all changes',
    ]
    for item in mitigation:
        p = doc.add_paragraph(item)
        p.style = 'List Bullet'

    doc.add_page_break()

    # Resource Requirements
    doc.add_heading('Resource Requirements', 1)

    doc.add_heading('Development Time', 2)
    time_table = doc.add_table(rows=4, cols=2)
    time_table.style = 'Light Grid Accent 1'

    time_header = time_table.rows[0].cells
    time_header[0].text = 'Scenario'
    time_header[1].text = 'Estimated Hours'

    time_data = [
        ('Minimum (focused implementation)', '16-24 hours'),
        ('Recommended (with testing)', '30-40 hours'),
        ('Conservative (with documentation)', '40-60 hours'),
    ]

    for i, (scenario, hours) in enumerate(time_data, 1):
        row = time_table.rows[i].cells
        row[0].text = scenario
        row[1].text = hours

    doc.add_heading('Skills Required', 2)
    skills = [
        'Python programming (intermediate level)',
        'Agent-based modeling (Mesa framework)',
        'Understanding of utility theory and discrete choice models',
        'Git version control',
        'Basic understanding of transportation modeling',
    ]
    for skill in skills:
        p = doc.add_paragraph(skill)
        p.style = 'List Bullet'

    doc.add_heading('Tools Needed', 2)
    tools = [
        'Python 3.8 or higher',
        'Mesa framework',
        'NumPy, Pandas, Matplotlib',
        'Git',
        'Text editor or IDE (VS Code, PyCharm, etc.)',
    ]
    for tool in tools:
        p = doc.add_paragraph(tool)
        p.style = 'List Bullet'

    doc.add_page_break()

    # Conclusion
    doc.add_heading('Conclusion', 1)

    doc.add_paragraph(
        'The two MaaS ABM models currently have significant misalignments across nearly all '
        'categories in Table 1. The most critical issues are:'
    )

    critical_summary = [
        'Different scales (grid size 340% difference, population 650% difference)',
        'Different behavioral parameters (VOT 40× difference, extreme ASC test values)',
        'Different network structures (detailed stations vs hub-spoke)',
        'Different congestion models (BPR parameters 5× different)',
        'No reproducibility (random seeds not set)',
    ]
    for item in critical_summary:
        p = doc.add_paragraph(item)
        p.style = 'List Bullet'

    doc.add_paragraph(
        '\nHowever, all identified issues are fixable with systematic implementation of the '
        'provided code fixes. The estimated effort is 4-5 weeks part-time or 1-2 weeks full-time.'
    )

    doc.add_paragraph(
        '\nAfter calibration, the models will produce comparable results for all non-market-clearing '
        'aspects, enabling valid analysis of centralized vs. decentralized institutional designs.'
    )

    doc.add_heading('Recommendations', 2)

    recommendations = [
        'Proceed with calibration following the phased approach outlined in this report',
        'Prioritize Critical (P1) fixes first, as these have the largest impact',
        'Test thoroughly after each phase before proceeding to the next',
        'Use the provided validation script to verify alignment',
        'Document all remaining architectural differences clearly',
        'Consider publishing the calibration methodology as it may benefit other researchers',
    ]
    for i, rec in enumerate(recommendations, 1):
        p = doc.add_paragraph(f'{i}. {rec}')

    doc.add_heading('Expected Outcomes', 2)

    doc.add_paragraph(
        'Upon successful calibration, you will have:'
    )

    outcomes = [
        'Two models with identical non-institutional parameters',
        'Reproducible results with common random seeds',
        'Valid comparison of centralized vs decentralized designs',
        'Publishable results with clear attribution of differences',
        'Foundation for policy analysis and recommendations',
    ]
    for outcome in outcomes:
        p = doc.add_paragraph(outcome)
        p.style = 'List Bullet'

    doc.add_page_break()

    # Appendix
    doc.add_heading('Appendix: Quick Reference Tables', 1)

    doc.add_heading('Parameter Quick Reference', 2)

    param_ref_table = doc.add_table(rows=13, cols=4)
    param_ref_table.style = 'Light Grid Accent 1'

    param_ref_header = param_ref_table.rows[0].cells
    param_ref_header[0].text = 'Parameter'
    param_ref_header[1].text = 'Centralized'
    param_ref_header[2].text = 'Decentralized Current'
    param_ref_header[3].text = 'Decentralized Target'

    param_ref_data = [
        ('Grid Size', '85×85', '25×25', '85×85'),
        ('Commuters', '130', '20', '130'),
        ('Steps', '120', '100', '120'),
        ('BPR α', '0.03', '0.15', '0.03'),
        ('BPR β', '1.5', '4.0', '1.5'),
        ('VOT Low', '5', '0.13', '5'),
        ('VOT Mid', '10', '0.25', '10'),
        ('VOT High', '20', '0.50', '20'),
        ('Uber1 Cap', '15', '50', '15'),
        ('Uber1 Price', '15.5', '1.2', '15.5'),
        ('Income Dist', '[0.5,0.3,0.2]', '[0.3,0.5,0.2]', '[0.5,0.3,0.2]'),
        ('Random Seed', 'None', 'None', '42'),
    ]

    for i, (param, cent, decent_curr, decent_target) in enumerate(param_ref_data, 1):
        row = param_ref_table.rows[i].cells
        row[0].text = param
        row[1].text = str(cent)
        row[2].text = str(decent_curr)
        row[3].text = str(decent_target)

    doc.add_page_break()

    # Contact and Support
    doc.add_heading('Contact and Support', 1)

    doc.add_paragraph(
        'For questions or support regarding this calibration analysis:'
    )

    support_items = [
        'Project scope and overview: See Executive Summary section',
        'Technical details: See Detailed Analysis by Category section',
        'Implementation guidance: See Recommended Code Fixes section',
        'Validation procedures: See Validation Criteria section',
    ]
    for item in support_items:
        p = doc.add_paragraph(item)
        p.style = 'List Bullet'

    doc.add_heading('Deliverables Provided', 2)

    deliverables = [
        'This comprehensive DOCX report',
        'MaaS_ABM_Calibration_Report.md - Detailed markdown report',
        'Calibration_Code_Fixes.md - Ready-to-use code implementations',
        'Implementation_Checklist.md - Step-by-step guide',
        'validation_script.py - Automated validation tool',
        'Executive_Summary.md - High-level overview',
        'README_Calibration_Package.md - Package navigation guide',
    ]
    for item in deliverables:
        p = doc.add_paragraph(item)
        p.style = 'List Bullet'

    # Final note
    doc.add_paragraph('\n')
    final_note = doc.add_paragraph(
        'This calibration analysis was conducted on January 20, 2026. '
        'All code references are based on the current state of both repositories at that date.'
    )
    final_note.alignment = WD_ALIGN_PARAGRAPH.CENTER
    final_note.runs[0].italic = True

    return doc

if __name__ == "__main__":
    doc = create_calibration_report()
    doc.save('MaaS_ABM_Calibration_Report.docx')
    print("✅ DOCX report created successfully: MaaS_ABM_Calibration_Report.docx")

