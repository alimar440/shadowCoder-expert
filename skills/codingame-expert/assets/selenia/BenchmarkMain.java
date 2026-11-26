import com.codingame.gameengine.runner.SoloGameRunner;
import com.google.gson.Gson;
import java.nio.file.Files;
import java.nio.file.Path;

/** Headless adapter, original code. Arguments: test case, agent command, result JSON. */
public class BenchmarkMain {
    public static void main(String[] args) throws Exception {
        if (args.length != 3) throw new IllegalArgumentException("case agent-command output-json");
        SoloGameRunner runner = new SoloGameRunner();
        runner.setAgent(args[1]);
        runner.setTestCase(args[0]);
        var result = runner.simulate();
        Files.writeString(Path.of(args[2]), new Gson().toJson(result));
    }
}
