"""
AI Trend Analysis with CrewAI
Complete production-ready implementation with terminal input
"""

from crewai import Agent, Task, LLM, Crew, Process
import os
from dotenv import load_dotenv
from datetime import datetime
import argparse
import logging
import sys

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s | %(levelname)s | %(message)s',
    handlers=[
        logging.FileHandler('ai_analysis.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# Load environment variables
load_dotenv()


def validate_env():
    """Ensure required environment variables exist."""
    api_key = os.getenv("NEBIUS_API_KEY")
    if not api_key:
        logger.error("NEBIUS_API_KEY not found in environment")
        print("\n❌ Error: NEBIUS_API_KEY not found!")
        print("Please create a .env file with: NEBIUS_API_KEY=your_api_key_here\n")
        sys.exit(1)
    return api_key


def create_researcher(api_key: str) -> Agent:
    """Create the researcher agent."""
    return Agent(
        role='Senior Researcher',
        goal='Discover groundbreaking technologies and provide comprehensive analysis with relevant academic sources',
        verbose=True,
        llm=LLM(
            model="nebius/Qwen/Qwen3-235B-A22B-Thinking-2507",
            api_key=api_key,
            temperature=0.2
        ),
        backstory='A curious mind fascinated by cutting-edge innovation and the potential to change the world. Expert in finding the most relevant academic research for any topic.'
    )


def create_tasks(researcher: Agent, query: str) -> list:
    """Create tasks with the given query."""
    
    source_research_task = Task(
        description=f"""
        Research and identify the most relevant, current academic sources and references for: "{query}"
        Focus on finding real academic papers, research studies, and technical reports that directly relate to this topic.
        Provide 8-12 high-quality sources with proper academic citations including:
        - Author names and publication years
        - Real arXiv links, DOI numbers, or academic journal URLs
        - Brief description of why each source is relevant
        - Categorize sources by type (Academic Papers, Industry Research, Technical Reports, Case Studies)
        """,
        expected_output="""
        Provide a structured list of 8-12 relevant academic sources in the following format:
        **Source Title (Year)**: [URL] - Brief description of relevance to the topic
        
        Categories:
        - Academic Research & Technical Papers (4-5 sources)
        - Industry Frameworks & Tools (2-3 sources)
        - Model Architecture Research (2-3 sources)
        - Real-World Applications & Case Studies (2-3 sources)
        """,
        agent=researcher
    )
    
    research_task = Task(
        description=f"""
        Analyze and provide comprehensive insights about: "{query}"
        Discuss the technological foundations, emerging research, and real-world applications driving this area.
        Include potential challenges, ethical considerations, and expected impact on businesses and society.
        Provide a thorough, well-researched analysis.
        """,
        expected_output="""
        Provide a well-structured essay of 5 paragraphs:
        1. Introduction to the current state and emerging directions.
        2. Identification of key trends with justification.
        3. Explanation of the key technologies and research enabling it.
        4. Discussion of challenges, limitations, and ethical implications.
        5. Conclusion summarizing future outlook and potential influence.
        """,
        agent=researcher
    )
    
    rd_focus_task = Task(
        description=f"""
        Based on "{query}", generate specific research and development focus areas that organizations and researchers should prioritize.
        Provide 5 priority research domains and 4 technology integration opportunities that are directly relevant to the topic.
        Make them specific and actionable for R&D teams.
        """,
        expected_output="""
        Provide two sections:
        **Priority Research Domains:** (5 specific research areas)
        **Technology Integration Opportunities:** (4 specific integration opportunities)
        
        Format each as bullet points with brief explanations.
        """,
        agent=researcher
    )
    
    market_predictions_task = Task(
        description=f"""
        Based on "{query}", generate realistic market predictions and timeline for the next 3-5 years.
        Include specific predictions for enterprise adoption, market penetration, and societal integration.
        Provide 3 timeline phases with specific predictions and impact levels.
        """,
        expected_output="""
        Provide a market predictions table in markdown format with:
        - Timeline (3 phases)
        - Prediction (specific, measurable outcomes)
        - Impact Level (High, Transformational, or Paradigm-shifting)
        
        Make predictions specific to the topic and include realistic timeframes.
        """,
        agent=researcher
    )
    
    return [source_research_task, research_task, rd_focus_task, market_predictions_task]


def save_report(results, query: str, output_dir: str = "reports") -> str:
    """Save results to a markdown file."""
    try:
        os.makedirs(output_dir, exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = os.path.join(output_dir, f'ai_analysis_{timestamp}.md')
        
        # Extract results from TaskOutput objects
        source_results = results.tasks_output[0].raw
        main_analysis = results.tasks_output[1].raw
        rd_focus_results = results.tasks_output[2].raw
        market_predictions = results.tasks_output[3].raw
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("# 🚀 AI Trend Analysis Report\n\n")
            f.write("## Executive Summary\n\n")
            f.write(f"**Query**: {query}\n")
            f.write(f"**Analysis Date**: {datetime.now().strftime('%Y-%m-%d')}\n")
            f.write("**Research Agent**: Senior Researcher (CrewAI)\n")
            f.write("**AI Model**: nebius/Qwen/Qwen3-235B-A22B-Thinking-2507\n")
            f.write("**Status**: ✅ Successfully Completed\n\n")
            f.write("---\n\n")
            f.write("## 📊 Current AI Landscape Assessment\n\n")
            f.write(main_analysis)
            f.write("\n\n---\n\n")
            f.write("## 🔬 Research & Development Focus Areas\n\n")
            f.write(rd_focus_results)
            f.write("\n\n---\n\n")
            f.write("## 📚 Sources & References\n\n")
            f.write("### Research-Based Academic Sources\n\n")
            f.write("The following sources were identified by the AI researcher as most relevant:\n\n")
            f.write(source_results)
            f.write("\n\n---\n\n")
            f.write("## 📈 Market Predictions & Timeline\n\n")
            f.write(market_predictions)
            f.write("\n\n---\n\n")
            f.write(f"*Report generated by CrewAI Senior Researcher Agent | Analysis completed: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*")
        
        logger.info(f"Report saved successfully to {filename}")
        return filename
        
    except Exception as e:
        logger.error(f"Error saving report: {e}")
        raise


def get_query_from_user() -> str:
    """Get and validate query from user with interactive prompt."""
    print("\n" + "="*60)
    print("   AI TREND ANALYSIS - QUERY INPUT")
    print("="*60 + "\n")
    
    print("📋 Tips for better results:")
    print("  • Be specific (e.g., 'AI agents in healthcare' vs 'AI')")
    print("  • Mention timeframe if relevant (e.g., '2025 trends')")
    print("  • Include domain if needed (e.g., 'for enterprise')\n")
    
    print("💡 Example queries:")
    print("  • next major trend in artificial intelligence")
    print("  • impact of quantum computing on machine learning")
    print("  • AI agents in healthcare 2025")
    print("  • multimodal AI and future applications")
    print("  • edge AI deployment strategies\n")
    
    while True:
        query = input("🔍 Enter your research query: ").strip()
        
        if not query:
            print("⚠️  Query cannot be empty. Please try again.\n")
            continue
        
        if len(query) < 10:
            print("⚠️  Query too short. Please be more specific (at least 10 characters).\n")
            continue
        
        if len(query) > 200:
            print("⚠️  Query too long. Please keep it under 200 characters.\n")
            continue
        
        # Confirm query
        print(f"\n📝 Your query: '{query}'")
        confirm = input("   Proceed with this query? (y/n) [y]: ").lower().strip()
        
        if confirm in ['y', 'yes', '']:
            return query
        else:
            print("\n🔄 Let's try again...\n")


def run_analysis(query: str, output_dir: str, verbose: bool = False):
    """Execute the complete analysis workflow."""
    try:
        # Validate environment
        api_key = validate_env()
        
        # Create researcher and tasks
        logger.info("Creating AI researcher agent...")
        researcher = create_researcher(api_key)
        
        logger.info(f"Creating tasks for query: {query}")
        tasks = create_tasks(researcher, query)
        
        # Create crew
        tech_crew = Crew(
            agents=[researcher],
            tasks=tasks,
            process=Process.sequential,
            verbose=verbose
        )
        
        print(f"\n{'='*60}")
        print("🤖 AI RESEARCHER IS WORKING...")
        print(f"{'='*60}")
        print(f"Query: {query}")
        print(f"Tasks: {len(tasks)} sequential tasks")
        print(f"Output Directory: {output_dir}/")
        print(f"{'='*60}\n")
        
        # Execute analysis
        logger.info("Starting crew execution...")
        crew_results = tech_crew.kickoff()
        logger.info("Crew execution completed successfully")
        
        # Save report
        filename = save_report(crew_results, query, output_dir)
        
        print(f"\n{'='*60}")
        print("✅ ANALYSIS COMPLETE!")
        print(f"{'='*60}")
        print(f"📄 Report saved to: {filename}")
        print(f"📊 Total tasks completed: {len(tasks)}")
        print(f"⏱️  Completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"{'='*60}\n")
        
        # Optional: Print preview
        if verbose:
            print("\n📋 PREVIEW - First 500 characters of each section:\n")
            print("1️⃣  SOURCE RESEARCH:")
            print(crew_results.tasks_output[0].raw[:500] + "...\n")
            print("2️⃣  MAIN ANALYSIS:")
            print(crew_results.tasks_output[1].raw[:500] + "...\n")
            print("3️⃣  R&D FOCUS:")
            print(crew_results.tasks_output[2].raw[:500] + "...\n")
            print("4️⃣  MARKET PREDICTIONS:")
            print(crew_results.tasks_output[3].raw[:500] + "...\n")
        
        return filename
        
    except Exception as e:
        logger.error(f"Error during analysis: {e}", exc_info=True)
        print(f"\n❌ Error during analysis: {e}")
        print("Check ai_analysis.log for detailed error information.")
        sys.exit(1)


def main():
    """Main entry point with argument parsing."""
    parser = argparse.ArgumentParser(
        description='AI Trend Analysis using CrewAI - Generate comprehensive research reports',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Interactive mode (prompts for query)
  python main.py
  
  # Direct query via command line
  python main.py "impact of quantum computing on machine learning"
  
  # Custom output directory
  python main.py "AI agents in healthcare" -o custom_reports
  
  # Verbose mode (show detailed output)
  python main.py "edge AI deployment" -v
  
  # Combine options
  python main.py "multimodal AI trends" -o reports/2025 -v

For more information, visit: https://github.com/joaomdmoura/crewAI
        """
    )
    
    parser.add_argument(
        'query',
        nargs='?',
        default=None,
        help='Research query for AI trend analysis (enclose in quotes if multiple words)'
    )
    
    parser.add_argument(
        '-o', '--output-dir',
        default='reports',
        help='Output directory for reports (default: reports)'
    )
    
    parser.add_argument(
        '-v', '--verbose',
        action='store_true',
        help='Enable verbose output with task details and previews'
    )
    
    args = parser.parse_args()
    
    # Display banner
    print("\n" + "="*60)
    print("   🚀 AI TREND ANALYSIS POWERED BY CREWAI")
    print("="*60)
    
    # Get query from command line or prompt user
    if args.query:
        query = args.query
        logger.info(f"Using command-line query: {query}")
        print(f"\n📝 Using command-line query: '{query}'")
    else:
        query = get_query_from_user()
    
    # Run analysis
    run_analysis(query, args.output_dir, args.verbose)


if __name__ == "__main__":
    main()