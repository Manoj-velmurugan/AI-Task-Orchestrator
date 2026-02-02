#include "ns3/core-module.h"

#include <iostream>
#include <fstream>
#include <string>
#include <cstdlib>
#include <ctime>

using namespace ns3;

/* ---------------- TASK STRUCT ---------------- */
struct Task
{
  uint32_t taskId;
  uint32_t taskSize;
  uint32_t priority;
};

/* ---------------- RULE-BASED ROUTER ---------------- */
std::string
RuleBasedRouter (Task task)
{
  if (task.taskSize <= 1024)
    return "LOCAL";
  else if (task.taskSize <= 10240)
    return "EDGE";
  else
    return "CLOUD";
}

/* ---------------- RANDOM ROUTER ---------------- */
std::string
RandomRouter ()
{
  int r = rand () % 3;
  if (r == 0)
    return "LOCAL";
  else if (r == 1)
    return "EDGE";
  else
    return "CLOUD";
}

/* ---------------- ML-BASED ROUTER ---------------- */
std::string
MLBasedRouter (Task task)
{
  std::string command =
      "python3 /home/manoj23/ml-model/ml_predict.py " +
      std::to_string (task.taskSize) + " " +
      std::to_string (task.priority);

  int ret = system (command.c_str ());
  if (ret != 0)
    {
      std::cerr << "ERROR: ML script failed\n";
      return "CLOUD"; // safe fallback
    }

  std::ifstream inFile ("/home/manoj23/ml-model/ml_result.txt");
  std::string result;
  inFile >> result;
  inFile.close ();

  if (result == "")
    return "CLOUD";

  return result;
}

/* ---------------- LATENCY MODEL ---------------- */
double
GetExecutionLatency (std::string node)
{
  if (node == "LOCAL")
    return 5.0;
  else if (node == "EDGE")
    return 30.0;
  else
    return 200.0;
}

/* ---------------- MAIN ---------------- */
int
main (int argc, char *argv[])
{
  srand (time (0));

  /* Open CSV file with absolute path */
  std::ofstream outFile;
  outFile.open ("/home/manoj23/results_comparison.csv");

  if (!outFile.is_open ())
    {
      std::cerr << "ERROR: Could not open results_comparison.csv\n";
      return 1;
    }

  /* CSV Header */
  outFile << "taskId,taskSize,priority,"
          << "ruleNode,ruleLatency,"
          << "mlNode,mlLatency,"
          << "randomNode,randomLatency"
          << std::endl;

  /* Run comparison for multiple tasks */
  for (uint32_t i = 1; i <= 1000; ++i)
    {
      Task task;
      task.taskId = i;
      task.taskSize = (rand() % 500000) + 10000;
      task.priority = i % 3;

      std::string ruleNode = RuleBasedRouter (task);
      double ruleLatency = GetExecutionLatency (ruleNode);

      std::string mlNode = MLBasedRouter (task);
      double mlLatency = GetExecutionLatency (mlNode);

      std::string randomNode = RandomRouter ();
      double randomLatency = GetExecutionLatency (randomNode);

      /* Write to CSV */
      outFile << task.taskId << ","
              << task.taskSize << ","
              << task.priority << ","
              << ruleNode << ","
              << ruleLatency << ","
              << mlNode << ","
              << mlLatency << ","
              << randomNode << ","
              << randomLatency
              << std::endl;

      /* Console log */
      std::cout << "Task " << task.taskId
                << " | RULE=" << ruleNode
                << " | ML=" << mlNode
                << " | RANDOM=" << randomNode
                << std::endl;
    }

  outFile.close ();

  std::cout << "\nComparison results saved to /home/manoj23/results_comparison.csv\n";

  Simulator::Run ();
  Simulator::Destroy ();

  return 0;
}
